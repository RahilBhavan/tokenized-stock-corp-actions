import contextlib
from copy import deepcopy
from datetime import datetime, timezone
from io import BytesIO, StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlparse
import unittest
from unittest.mock import patch
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit


WAD = 10**18
REPAIR = audit.replay.CACHE / "repair"
CUTOFF = int(datetime.fromisoformat("2026-11-26T19:59:00Z").timestamp())


def cached(path):
    if not path.is_file():
        raise unittest.SkipTest("original capture is unavailable; see docs/SOURCES.md")
    return audit.load(path)


def rediscover(test, snapshot, event, target, as_of=CUTOFF):
    searches = {entry["url"]: entry["response"] for entry in snapshot["entries"].values()
                if "request" not in entry and "response" in entry}
    calls = {(entry["url"], entry["request"]["method"], str(entry["request"]["params"])): entry["response"]
             for entry in snapshot["entries"].values() if "request" in entry}
    tip = int(snapshot["entries"]["search-tip"]["request"]["params"][0], 16)
    by_time = {as_of + 1: tip + 1}
    for window in snapshot["windows"]:
        start, end = (int(datetime.fromisoformat(window[key]).timestamp()) for key in ("from", "through"))
        by_time[start] = window["first_block"]
        by_time[end + 1] = window["last_block"] + 1
    for observed in audit.observations(snapshot):
        if observed.get("event_effective_time"):
            by_time[int(datetime.fromisoformat(observed["event_effective_time"]).timestamp())] = observed["effective_block"]

    def rpc(entry):
        request = entry["request"]
        return calls[entry["url"], request["method"], str(request["params"])]

    original = audit.Reader.header
    with contextlib.ExitStack() as patches:
        patches.enter_context(patch.object(audit.replay, "read_rpc", side_effect=rpc))
        patches.enter_context(patch.object(audit, "public_json", side_effect=searches.__getitem__))
        patches.enter_context(patch.object(audit.Reader, "first_at", side_effect=lambda t, _: by_time[t]))
        patches.enter_context(patch.object(audit.Reader, "header", autospec=True,
            side_effect=lambda reader, height, label=None: {"number": hex(tip + 32)}
            if height == "latest" else original(reader, height, label)))
        fresh = audit.discover(event, target, as_of)
    test.assertEqual(fresh["status"], "candidates", fresh.get("error"))
    return fresh


class AuditTests(unittest.TestCase):
    def test_split_ratio_uses_integers_and_detects_single_wei_error(self):
        event = {"kind": "split", "ratio": [3, 1]}
        before = WAD + 3195
        match = audit.amount(event, {}, before, 3 * before)
        self.assertEqual(match["observed_bps"], "20000.00000000")
        self.assertEqual(match["error_bps"], "0.00000000")
        self.assertTrue(match["exact_split_ratio"])
        self.assertFalse(audit.amount(event, {}, before, 3 * before - 1)["exact_split_ratio"])
        self.assertTrue(audit.amount({"kind": "split", "ratio": [1, 5]}, {}, 5 * WAD, WAD)["exact_split_ratio"])

    def test_unknown_deductions_and_zero_deductions_are_distinct(self):
        event = {"kind": "dividend", "gross_usd": "0.27", "price": {"usd": "352.78"}}
        unknown = audit.amount(event, {}, WAD, WAD)
        self.assertEqual(unknown["observed_bps"], "0.00000000")
        self.assertIsNone(unknown["expected_bps"])
        self.assertIsNone(unknown["error_bps"])
        known = audit.amount(event, {"deductions": {"withholding": "0.30", "distribution_fee": "0.05"}},
                             WAD, 1000500389301980219)
        self.assertEqual(known["expected_bps"], "4.97477181")
        self.assertEqual(known["error_bps"], "0.02912121")
        zero_fee = audit.amount(event, {"deductions": {"withholding": "0"}}, WAD, WAD)
        self.assertEqual(zero_fee["expected_bps"], zero_fee["gross_yield_bps"])
        self.assertIsNone(audit.amount(event, {})["observed_bps"])

    def test_dst_and_overnight_reporting(self):
        sample = {"effective_block_time": "2026-09-18T00:06:59Z", "event_effective_time": None}
        result = audit.timing({"ex_date": "2026-09-18", "kind": "dividend"},
                              {"product": "ondo", "promise": {"rule": "ondo_dividend_window"}}, sample)
        self.assertEqual(result["effective_et"], "2026-09-17T20:06:59-04:00")
        self.assertEqual(result["ex_calendar_day_delta_et"], -1)
        self.assertEqual(result["seconds_from_promise_reference"], -181)
        self.assertEqual(result["seconds_from_prior_calendar_day_20_et"], 419)

    def test_ondo_dividend_window_edges(self):
        event = {"ex_date": "2026-09-18", "kind": "dividend"}
        target = {"product": "ondo", "promise": {"rule": "ondo_dividend_window"}}

        def verdict(block_time):
            return audit.timing(event, target, {"effective_block_time": block_time, "event_effective_time": None})
        window = "within_documented_possible_halt_window"
        outside = "outside_documented_possible_halt_window"
        # 20:00 ET on 2026-09-17 is 00:00:00Z; the window is 19:50:00 to 20:10:00 ET inclusive.
        self.assertEqual(verdict("2026-09-17T23:49:59Z")["reference_verdict"], outside)
        early = verdict("2026-09-17T23:50:00Z")
        self.assertEqual(early["reference_verdict"], window)
        self.assertEqual(early["seconds_from_prior_calendar_day_20_et"], -600)
        self.assertEqual(verdict("2026-09-18T00:10:00Z")["reference_verdict"], window)
        self.assertEqual(verdict("2026-09-18T00:10:01Z")["reference_verdict"], outside)
        self.assertEqual(verdict("2026-09-18T00:10:00Z")["seconds_from_promise_reference"], 0)

    def test_ex_day_verdict_before_on_and_after(self):
        event = {"ex_date": "2026-11-19", "pay_date": "2026-12-10", "kind": "dividend"}
        target = {"product": "ondo"}

        def timed(block_time):
            return audit.timing(event, target, {"effective_block_time": block_time, "event_effective_time": None})
        # ET midnight is 05:00Z in November.
        self.assertEqual(timed("2026-11-19T04:59:59Z")["ex_day_verdict"], "before_ex_date")
        on_ex = timed("2026-11-19T05:00:00Z")
        self.assertEqual(on_ex["ex_day_verdict"], "on_ex_date")
        self.assertEqual(on_ex["ex_calendar_day_delta_et"], 0)
        self.assertEqual(timed("2026-11-20T05:00:00Z")["ex_day_verdict"], "after_ex_date")

    def test_xstocks_guide_is_0030_utc_the_day_after_ex_date(self):
        event = {"ex_date": "2026-11-19", "kind": "dividend"}
        target = {"product": "xstocks", "promise": {"rule": "xstocks_guide"}}

        def timed(block_time, scheduled):
            return audit.timing(event, target, {"effective_block_time": block_time, "event_effective_time": scheduled})
        exact = timed("2026-11-20T00:30:00Z", "2026-11-20T00:30:00Z")
        self.assertEqual(exact["reference_verdict"], "schedule_matches_current_guide")
        self.assertEqual(exact["xstocks_current_dividend_guide"]["utc"], "2026-11-20T00:30:00Z")
        self.assertEqual(exact["xstocks_current_dividend_guide"]["seconds_from_reference"], 0)
        self.assertEqual(exact["seconds_from_promise_reference"], 0)
        self.assertEqual(timed("2026-11-20T01:30:00Z", "2026-11-20T01:30:00Z")["reference_verdict"],
                         "schedule_differs_from_current_guide")
        self.assertEqual(timed("2026-11-20T00:30:00Z", None)["reference_verdict"],
                         "only_actual_block_available_for_guide_comparison")

    def test_cutoff_and_repeated_header_times(self):
        reader = audit.Reader(4663)
        reader.epoch = [0, 1, 1, 1, 2, 2, 4, 5].__getitem__
        self.assertEqual(reader.first_at(1, 7), 1)
        self.assertEqual(reader.first_at(2, 7), 4)
        self.assertEqual(reader.first_at(3, 7), 6)
        self.assertEqual(reader.first_at(6, 7), 8)

    def test_future_schedule_is_pending_without_network(self):
        event = {"ex_date": "2026-12-02", "pay_date": "2026-12-23"}
        target = {"chain": 8453, "product": "coinbase"}
        as_of = int(datetime(2026, 11, 26, tzinfo=timezone.utc).timestamp())
        with patch.object(audit.replay, "read_rpc", side_effect=AssertionError("unexpected read")):
            self.assertEqual(audit.discover(event, target, as_of)["status"], "pending")
        self.assertEqual(len(audit.windows(event, target)), 2)

    def test_report_replays_receipt_and_pins(self):
        snapshot = cached(audit.EVIDENCE / "historical-rpc.json")
        config = cached(audit.EVIDENCE / "events.json")
        rows = audit.report(config, snapshot)
        self.assertEqual(len(rows), len({row["target"] for row in rows}))
        sandisk = next(row for row in rows if row["target"] == "SNDK-2026-11-20-xstocks-eth")
        self.assertTrue(sandisk["exact_split_ratio"])
        self.assertEqual(sandisk["timing"]["seconds_from_ex_regular_open"], -17989)
        soxx = next(row for row in rows if row["target"] == "SOXX-2026-11-05-rhj-rh")
        self.assertTrue(soxx["exact_split_ratio"])
        self.assertEqual(len(soxx["candidates"]), 3)
        self.assertIn("invalid_candidate", soxx["candidates"][1])
        self.assertEqual(soxx["selected_observation"], soxx["candidates"][-1])
        self.assertEqual(sum(row["exact_split_ratio"] is True for row in rows), 5)

    def test_future_path_discovers_unpinned_history_using_saved_rpc_responses(self):
        key = "SNDK-2026-11-20-xstocks-eth"
        snapshot = cached(audit.EVIDENCE / "historical-rpc.json")["targets"][key]
        event = next(e for e in audit.load(audit.PUBLIC_CONFIG)["events"] if key in e["targets"])
        anchored = event["targets"][key]
        # The December path is given an address and window only, without an activation or transaction.
        target = {k: anchored[k] for k in ("product", "chain", "address", "scan_utc")}
        fresh = rediscover(self, snapshot, event, target)
        self.assertEqual(audit.observations(fresh), audit.observations(snapshot))

    def test_discover_both_ondo_topics_and_archive_pause(self):
        config = audit.load(audit.PUBLIC_CONFIG)
        cases = (
            ("SOXX-2026-11-05-ondo-bnb", "ondo-splits", audit.ONDO_APPLIED, -125, 13089, 131725049),
            ("SNDK-2026-11-20-ondo-bnb", "ondo-splits", audit.ONDO_APPLIED, 0, 8065, 134603491),
            ("COST-2026-11-24-ondo-bnb", "december-cutoff", audit.measurement_spec(
                {"product": "ondo", "spec": "ondo-bsc"})["event_topic"], None, -48238, None),
        )
        for key, name, topic, residual, offset, pause in cases:
            with self.subTest(target=key):
                snapshot = cached(REPAIR / (name + ".json"))["targets"][key]
                event = next(e for e in config["events"] if key in e["targets"])
                fresh = rediscover(self, snapshot, event, event["targets"][key])
                self.assertEqual(fresh["samples"][0]["event_topic"], topic)
                row, = audit.report(config, {"targets": {key: fresh}, "selection": [key]})
                self.assertEqual(row["status"], "measured")
                self.assertEqual(row["split_cross_product_residual"], residual)
                self.assertEqual(row["timing"]["seconds_from_ex_regular_open"], offset)
                observed = row["selected_observation"]
                self.assertEqual(observed["before_paused"], pause is not None)
                self.assertFalse(observed["after_paused"])
                self.assertEqual(observed.get("pause_start_block"), pause)
                if pause:
                    damaged = deepcopy(fresh)
                    entry = damaged["entries"]["change0.pause-start"]
                    entry["response"]["result"] = entry["response"]["result"][:-1] + "0"
                    self.assertIn("invalid_candidate", audit.observations(damaged)[0])

    def test_rhj_uses_wide_filtered_mainnet_logs_and_exact_archive_calls(self):
        config = audit.load(audit.PUBLIC_CONFIG)
        bundle = cached(REPAIR / "december-cutoff.json")
        for symbol, bps in (("MSFT", "13.23655196"), ("COST", "192.88667086")):
            event = next(e for e in config["events"] if e["symbol"] == symbol)
            key = event["id"] + "-rhj-rh"
            fresh = rediscover(self, bundle["targets"][key], event, event["targets"][key])
            filters = [entry for name, entry in fresh["entries"].items() if name.startswith("logs.")]
            self.assertEqual(len(filters), 1)
            self.assertEqual(filters[0]["url"], audit.RPC[4663][1])
            scope = filters[0]["request"]["params"][0]
            self.assertGreater(int(scope["toBlock"], 16) - int(scope["fromBlock"], 16), 2_000_000)
            self.assertEqual(fresh["entries"]["change0.before"]["url"], audit.RHJ_ARCHIVE)
            self.assertEqual(audit.observations(fresh)[0]["change_bps"], bps)

    def test_attribution_anchors_keep_later_unassigned_changes_separate(self):
        config = audit.load(audit.PUBLIC_CONFIG)
        event = next(e for e in config["events"] if e["symbol"] == "COST")
        key = event["id"] + "-rhj-rh"
        capture = cached(REPAIR / "december-cutoff.json")["targets"][key]
        expected, = audit.observations(capture)
        other = {**expected, "effective_block_hash": "different", "effective_block_time": "2026-12-04T15:00:00Z"}
        self.assertEqual(audit.choose_observation([expected, other], event["targets"][key]), expected)
        self.assertIsNone(audit.choose_observation([expected, other], {}))

    def test_rpc_retry_backoff_and_fixed_attempt_limit(self):
        limited = HTTPError("https://example.com", 429, "rate limit", {"Retry-After": "2"}, BytesIO())
        with patch.object(audit.replay, "read_rpc", side_effect=[limited, {"result": "ok"}]) as read, \
                patch.object(audit, "sleep") as sleep:
            self.assertEqual(audit.read_with_retry({}), {"result": "ok"})
            sleep.assert_called_once_with(2)
            self.assertEqual(read.call_count, 2)
        self.addCleanup(limited.close)
        with patch.object(audit.replay, "read_rpc", side_effect=limited) as read, patch.object(audit, "sleep"):
            with self.assertRaises(HTTPError):
                audit.read_with_retry({})
            self.assertEqual(read.call_count, 4)

    def test_eth_reader_falls_back_to_archive_rpc_on_http_error(self):
        reader = audit.Reader(1)
        limited = HTTPError("https://eth.drpc.org", 429, "rate limit", {}, BytesIO())
        self.addCleanup(limited.close)
        seen = []

        def fake_read(entry):
            seen.append(entry["url"])
            if entry["url"] == audit.RPC[1][0]:
                raise limited
            return {"jsonrpc": "2.0", "id": 1, "result": "0x1"}

        with patch.object(audit, "read_with_retry", side_effect=fake_read):
            self.assertEqual(reader.get("eth_chainId", [], "chain-id"), "0x1")
        self.assertEqual(seen, [audit.RPC[1][0], audit.ETH_ARCHIVE_FALLBACK])
        self.assertEqual(reader.entries["chain-id"]["url"], audit.ETH_ARCHIVE_FALLBACK)

    def test_log_range_limit_bisects_without_gaps(self):
        reader = audit.Reader(4663)
        def get(method, params, label, *, logs):
            bounds = params[0]
            start, end = int(bounds["fromBlock"], 16), int(bounds["toBlock"], 16)
            if end - start > 1:
                raise ValueError("exceed maximum block range")
            return list(range(start, end + 1))
        with patch.object(reader, "get", side_effect=get):
            self.assertEqual(list(reader.logs("address", ["topic"], 20, 26)), list(range(20, 27)))

    def test_pay_date_close_requests_a_range_and_requires_exact_day(self):
        event = {"symbol": "AAPL", "ex_date": "2026-11-12", "pay_date": "2026-11-16"}
        target = {"fetch_close": "pay_date"}
        prices = [{"date": "11/16/2026", "close": "$200.00"},
                  {"date": "11/13/2026", "close": "$199.00"}]
        response = {"data": {"tradesTable": {"rows": prices}}}
        with patch.object(audit, "public_json", return_value=response) as request:
            self.assertIsNone(audit.capture_close(event, target, audit.instant("2026-11-16", 17)))
            request.assert_not_called()
            self.assertEqual(audit.capture_close(event, target, CUTOFF)["usd"], "200.00")
            query = parse_qs(urlparse(request.call_args.args[0]).query)
            self.assertLess(query["fromdate"], query["todate"])
            response["data"]["tradesTable"]["rows"] = prices[1:]
            self.assertIn("error", audit.capture_close(event, target, CUTOFF))
            request.return_value = {"data": None, "status": {"rCode": 400, "bCodeMessage": "Bad date"}}
            self.assertIn("Bad date", audit.capture_close(event, target, CUTOFF)["error"])

    def test_spy_uses_etf_close_and_has_no_invented_net_error(self):
        event = {"symbol": "SPY", "asset_class": "etf", "ex_date": "2026-11-26",
                 "kind": "dividend", "gross_usd": "1.9"}
        response = {"data": {"tradesTable": {"rows": [{"date": "11/25/2026", "close": "$760.00"}]}}}
        with patch.object(audit, "public_json", return_value=response) as request:
            close = audit.capture_close(event, {"fetch_close": "prior_close"}, CUTOFF)
            self.assertEqual(parse_qs(urlparse(request.call_args.args[0]).query)["assetclass"], ["etf"])
        self.assertEqual(close["usd"], "760.00")
        scenario = audit.amount(event, {"price": close}, WAD, WAD + 2 * 10**15)
        self.assertEqual(scenario["gross_yield_bps"], "25.00000000")
        self.assertIsNone(scenario["error_bps"])

    def test_unique_log_without_attribution_is_a_diagnostic(self):
        config = audit.load(audit.PUBLIC_CONFIG)
        event = next(e for e in config["events"] if e["symbol"] == "COST")
        key = event["id"] + "-ondo-bnb"
        event["targets"][key].pop("attribution")
        bundle = cached(REPAIR / "december-cutoff.json")
        bundle["selection"] = [key]
        row, = audit.report(config, bundle)
        self.assertEqual(row["status"], "unattributed_candidate")
        self.assertIsNone(row["observed_bps"])
        self.assertEqual(row["unattributed_candidate_diagnostics"]["observed_bps"], "195.21043537")

    def test_partial_failure_saves_and_replays_all_rows_with_nonzero_exit(self):
        with TemporaryDirectory() as directory:
            snapshot = Path(directory) / "capture.json"
            def discover(event, target, as_of):
                status = "unresolved" if target["product"] == "robinhood" else "pending"
                return {"entries": {}, "samples": [], "windows": [], "status": status}
            argv = ["audit.py", "capture", "--group", "december", "--as-of", "2026-11-15T00:00:00Z",
                    "--target", "COST-2026-11-24-rhj-rh", "--target", "SPY-2026-12-18-xstocks-eth",
                    "--snapshot", str(snapshot)]
            with patch.object(sys, "argv", argv), patch.object(audit, "discover", side_effect=discover), \
                    contextlib.redirect_stdout(StringIO()) as captured:
                self.assertEqual(audit.main(), 1)
            self.assertEqual([json.loads(line)["status"] for line in captured.getvalue().splitlines()],
                             ["unresolved", "pending"])
            with patch.object(sys, "argv", ["audit.py", "replay", "--snapshot", str(snapshot)]), \
                    contextlib.redirect_stdout(StringIO()) as replayed:
                self.assertEqual(audit.main(), 1)
            self.assertEqual(captured.getvalue(), replayed.getvalue())

    def test_distribution_workbook_uses_exact_ticker_cusip_and_ex_date(self):
        ns = audit.XLSX_NS[1:-1]
        strings = "<si><t>SPY</t></si><si><t>12/18/2026</t></si>"
        row = '<row r="4"><c r="B4" t="s"><v>0</v></c><c r="C4"><v>78462F103</v></c>'
        row += '<c r="D4" t="s"><v>1</v></c><c r="G4"><v>1.9</v></c></row>'
        workbook = BytesIO()
        with ZipFile(workbook, "w") as archive:
            archive.writestr("xl/sharedStrings.xml", f'<sst xmlns="{ns}">{strings}</sst>')
            archive.writestr("xl/worksheets/sheet1.xml", f'<worksheet xmlns="{ns}">{row}</worksheet>')
        self.assertEqual(audit.spy_distribution(workbook.getvalue(), "2026-12-18")["cells"]["G"], "1.9")
        self.assertIsNone(audit.spy_distribution(workbook.getvalue(), "2026-12-19"))


class EarlierReplayTests(unittest.TestCase):
    def test_earlier_replay_requires_a_matching_snapshot(self):
        with patch.object(sys, "argv", ["audit", "replay", "--group", "earlier_2026"]), \
                contextlib.redirect_stderr(StringIO()) as errors:
            with self.assertRaises(SystemExit) as result:
                audit.main()
        self.assertEqual(result.exception.code, 2)
        self.assertIn("earlier_2026 replay requires --snapshot", errors.getvalue())

    def test_earlier_replay_rejects_a_historical_snapshot(self):
        with TemporaryDirectory() as directory:
            snapshot = Path(directory) / "historical.json"
            snapshot.write_text(json.dumps({"selection": ["AAPL-2026-11-09:on-ethereum"]}))
            args = ["audit", "replay", "--group", "earlier_2026", "--snapshot", str(snapshot)]
            with patch.object(sys, "argv", args), contextlib.redirect_stderr(StringIO()) as errors:
                with self.assertRaises(SystemExit) as result:
                    audit.main()
            self.assertEqual(result.exception.code, 2)
            self.assertIn("snapshot targets do not match", errors.getvalue())
