from copy import deepcopy
from decimal import Decimal
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import audit
import dividend_scenarios as dividends
import render_summary as render
import verify_results as verify

NS = {"svg": "http://www.w3.org/2000/svg"}


def contrast(a, b):
    def luminance(color):
        channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
        return sum(weight * value for weight, value in zip((0.2126, 0.7152, 0.0722), linear))
    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.splits = [row for row in dividends.report_rows(dividends.HISTORICAL) if row["kind"] == "split"]
        self.dividends = dividends.observed_dividends()
        self.yields = dividends.reference_yields(self.dividends)

    def test_report_table_matches_public_calculations(self):
        report = (audit.ROOT / "docs/RESULTS.md").read_text()
        self.assertIn(dividends.scenario_table(self.dividends), report)
        self.assertIn(dividends.xstocks_table(self.dividends), report)
        rows = {row["target"]: row for row in self.dividends}
        cost = dividends.scenario(rows["COST-2026-11-24-ondo-bnb"], self.yields)
        self.assertLess(cost["net"][0], Decimal("195.21043537"))
        self.assertGreater(cost["net"][1], Decimal("195.21043537"))
        self.assertIsNone(dividends.scenario(rows["SPY-2026-09-18-ondo-eth"], self.yields))
        with self.assertRaisesRegex(ValueError, "outside the scenario domain"):
            dividends.reference_yields([dict(rows["COST-2026-11-24-ondo-bnb"], gross_yield_bps="10000")])
        with self.assertRaisesRegex(ValueError, "outside the scenario domain"):
            dividends.reference_yields([dict(rows["COST-2026-11-24-ondo-bnb"], gross_yield_bps="0")])

    def test_source_close_scenario_rounds_exact_ninth_decimal_half_up(self):
        # 0.70 * 10000 * 0.25 / 70_000_000_000 = 0.000000025 exactly (even 8th digit, half-unit 9th digit).
        # ROUND_HALF_UP produces 0.00000003 whereas default ROUND_HALF_EVEN produces 0.00000002.
        with patch.object(dividends, "public_event", return_value={"gross_usd": "0.25"}), \
                patch.dict(dividends.SOURCE_CLOSES, {"SYNTH-TIE": Decimal("70000000000")}):
            self.assertEqual(dividends.source_close_scenario("SYNTH-TIE"), Decimal("0.00000003"))

    def test_source_close_scenario_equals_observed_at_eight_decimals(self):
        rows = {row["event"]: row for row in dividends.xstocks_equity_dividends(self.dividends)}
        matches = {"AAPL-2026-05-11": "6.44347470", "AAPL-2026-08-10": "6.03197906",
                   "MSFT-2026-11-19": "13.49623247", "COST-2026-11-24": "191.27250868"}
        exceptions = {"AAPL-2026-02-09": "6.54393787", "AAPL-2026-11-12": "5.31451227"}
        self.assertEqual(set(rows), set(matches) | set(exceptions))
        for key, row in rows.items():
            with self.subTest(event=key):
                scenario = dividends.source_close_scenario(key)
                observed = Decimal(f"{dividends.observed_bps(row):.8f}")
                self.assertEqual(f"{scenario:.8f}", matches.get(key) or exceptions[key])
                if key in matches:
                    self.assertEqual(scenario, observed)
                else:
                    self.assertNotEqual(scenario, observed)
                # The pinned close must itself reproduce the published eight-decimal gross yield.
                dividends.check_close(key, dividends.public_event(key),
                                      str(dividends.SOURCE_CLOSES[key]), self.yields)
        # From the rounded published yields the match is only to the ninth decimal, which the README discloses.
        rounded = dividends.scenario(rows["MSFT-2026-11-19"], self.yields)["net"][0]
        self.assertNotEqual(rounded, Decimal("13.49623247"))
        report = (audit.ROOT / "docs/RESULTS.md").read_text()
        self.assertIn("holds only from these unrounded closes", report)
        self.assertIn("unrounded source closes", (audit.ROOT / "README.md").read_text())

    def test_expanded_2026_xstocks_equity_check(self):
        expanded = dividends.observed_dividends(include_earlier_2026=True)
        xstocks = sorted(dividends.xstocks_equity_dividends(expanded),
                         key=lambda r: (r["ex_date_et"], r["symbol"]))
        self.assertEqual(len(xstocks), 13)
        report = (audit.ROOT / "docs/RESULTS.md").read_text()
        self.assertIn(dividends.xstocks_table(xstocks), report)
        yields = dividends.reference_yields(xstocks)
        expected_matches = {
            "AAPL-2026-05-11", "MSFT-2026-05-21", "NVDA-2026-06-04",
            "AAPL-2026-08-10", "MSFT-2026-08-20", "NVDA-2026-09-10",
            "COST-2026-10-30", "MSFT-2026-11-19", "COST-2026-11-24",
        }
        expected_exceptions = {"AAPL-2026-02-09", "MSFT-2026-02-19", "NVDA-2026-03-11", "AAPL-2026-11-12"}
        self.assertEqual({row["event"] for row in xstocks}, expected_matches | expected_exceptions)
        q1_rows = [row for row in xstocks if row["ex_date_et"] < "2026-04-01"]
        post_april_rows = [row for row in xstocks if row["ex_date_et"] >= "2026-05-01"]
        self.assertEqual(len(q1_rows), 3)
        self.assertEqual(len(post_april_rows), 10)
        for row in q1_rows:
            self.assertGreaterEqual(row["timing"]["pay_calendar_day_delta_et"], 0)
        for row in post_april_rows:
            self.assertLess(row["timing"]["ex_calendar_day_delta_et"], 0)
        for row in xstocks:
            key = row["event"]
            with self.subTest(event=key):
                scenario = dividends.source_close_scenario(key)
                observed = Decimal(f"{dividends.observed_bps(row):.8f}")
                if key in expected_matches:
                    self.assertEqual(scenario, observed)
                else:
                    self.assertNotEqual(scenario, observed)
                close = dividends.SOURCE_CLOSES.get(key) or dividends.EARLIER_2026_CLOSES[key]
                dividends.check_close(key, dividends.public_event(key), str(close), yields)

    def test_readme_answer_line_covers_splits_and_dividends(self):
        answer = next(line for line in (audit.ROOT / "README.md").read_text().splitlines()
                      if line.startswith("**Answer.**"))
        for phrase in ("every split landed on its ex-date at its declared ratio", "evening before ex-date",
                       "pay day for Coinbase", "Four of six core xStocks", "70%"):
            self.assertIn(phrase, answer)

    def test_all_six_xstocks_equity_scenarios(self):
        rows = dividends.xstocks_equity_dividends(self.dividends)
        expected = {
            "AAPL-2026-02-09": ("-0.301911015", "-0.308034328"),
            "AAPL-2026-05-11": ("-0.000000002", "-0.005936662"),
            "AAPL-2026-08-10": ("-0.000000005", "-0.005202312"),
            "AAPL-2026-11-12": ("0.001016387", "-0.003021542"),
            "MSFT-2026-11-19": ("0.000000007", "-0.026071444"),
            "COST-2026-11-24": ("0.000000001", "-5.373276081"),
        }
        self.assertEqual({row["event"] for row in rows}, set(expected))
        closes = dict(zip(expected, map(Decimal, ("278.12", "293.32", "313.33", "355.63", "508.29", "1097.91"))))
        expected_matches = {"AAPL-2026-05-11", "AAPL-2026-08-10", "MSFT-2026-11-19", "COST-2026-11-24"}
        rounding_bound = dividends.XSTOCKS_GROSS_YIELD_ROUNDING_BPS
        tolerance = dividends.XSTOCKS_MATCH_TOLERANCE_BPS
        matches = 0
        for row in rows:
            with self.subTest(event=row["event"]):
                key = row["event"]
                prior, adjusted = dividends.scenario(row, self.yields)["residual"]
                self.assertEqual((f"{prior:.9f}", f"{adjusted:.9f}"), expected[key])
                self.assertGreater(abs(adjusted), abs(prior))
                gross = Decimal(dividends.public_event(key)["gross_usd"])
                exact_prior = dividends.observed_bps(row) - dividends.XSTOCKS_RETAINED * dividends.BP * gross / closes[key]
                self.assertLessEqual(abs(prior - exact_prior), rounding_bound)
                if key in expected_matches:
                    self.assertLess(abs(exact_prior), Decimal("0.000000005"))
                    self.assertLess(abs(prior) + rounding_bound, tolerance)
                else:
                    self.assertGreater(abs(prior) - rounding_bound, tolerance)
                matches += abs(prior) <= tolerance
        self.assertEqual(matches, 4)

    def test_december_interim_rows_match_the_report(self):
        path = verify.EVIDENCE / "december-interim" / "results.ndjson"
        rows = {row["target"]: row for row in dividends.report_rows(path)}
        self.assertEqual(len(rows), 14)
        measured = {key for key, row in rows.items() if row["status"] == "measured"}
        cutoff = {row["target"]: row for row in dividends.report_rows(verify.EVIDENCE / "repair" / "december-cutoff.ndjson")}
        earlier = {key for key, row in cutoff.items() if row["status"] == "measured"}
        self.assertEqual(measured - earlier, {"NVDA-2026-12-02-rhj-rh"})
        for key in earlier:
            self.assertEqual(rows[key]["selected_observation"], cutoff[key]["selected_observation"])
        report = (audit.ROOT / "docs" / "RESULTS.md").read_text().split("## December interim capture")[1].split("\n## ")[0]
        for row in rows.values():
            for observation in row["candidates"]:
                value = Decimal(observation["change_bps"]).quantize(Decimal("0.00001"))
                self.assertIn(f"| {value} |", report)

    def test_reader_supplied_close_must_reproduce_yield(self):
        event = {"gross_usd": "0.25"}
        yields = {"test": Decimal("25")}
        self.assertEqual(dividends.check_close("test", event, "100.00", yields), "25.00000000")
        for usd, error in (("101", "does not reproduce"), ("NaN", "finite and positive"),
                           ("0", "finite and positive"), ("$100", "decimal USD close")):
            with self.subTest(usd=usd), self.assertRaisesRegex(ValueError, error):
                dividends.check_close("test", event, usd, yields)

    def test_earlier_apple_timing_and_evidence(self):
        earlier = dividends.report_rows(dividends.APPLE_HISTORY)
        expected = {
            "AAPL-2026-02-09-ondo-bnb": ("2026-02-08T20:05:52-05:00", -1, -4, "6.55974049"),
            "AAPL-2026-05-11-ondo-bnb": ("2026-05-10T20:05:50-04:00", -1, -4, "6.45611850"),
            "AAPL-2026-08-10-ondo-bnb": ("2026-08-09T20:05:53-04:00", -1, -4, "6.03268996"),
            "AAPL-2026-08-10-rhj-rh": ("2026-08-14T11:12:46-04:00", 4, 1, "5.66080061"),
        }
        self.assertEqual({row["target"] for row in earlier}, expected.keys())
        for row in earlier:
            key = row["target"]
            with self.subTest(target=key):
                event = dividends.public_event(row["event"])
                target = event["targets"][key]
                verify.check_row(row, event, target)
                timing = row["timing"]
                self.assertEqual((timing["effective_et"], timing["ex_calendar_day_delta_et"],
                                  timing["pay_calendar_day_delta_et"], row["observed_bps"]), expected[key])
                self.assertIn("Likely", row["attribution_or_error"])
                with self.assertRaisesRegex(ValueError, "Dividend arithmetic mismatch"):
                    verify.check_row(dict(row, gross_yield_bps="1.00000000"), event, target)

        november_start = {row["product"]: row["selected_observation"]["before_wad"] for row in self.dividends
                          if row["event"] == "AAPL-2026-11-12"}
        for product in ("ondo", "robinhood"):
            observations = [row["selected_observation"] for row in earlier if row["product"] == product]
            next_values = [obs["before_wad"] for obs in observations[1:]] + [november_start[product]]
            self.assertEqual([obs["after_wad"] for obs in observations], next_values)

    def test_november_evening_range(self):
        times = [row["timing"]["effective_et"][11:19] for row in self.dividends
                 if row["ex_date_et"].startswith("2026-11") and row["product"] != "coinbase"]
        self.assertEqual((min(times), max(times)), ("20:05:52", "21:13:20"))
        for path in ("README.md", "docs/RESULTS.md"):
            self.assertIn(f"between {min(times)} and {max(times)} ET", (audit.ROOT / path).read_text())

    def test_close_refetch_requires_exact_date_and_yield(self):
        mock_yields = {"COST-2026-11-24": Decimal("300")}
        with patch.object(audit, "capture_close") as fetch:
            fetch.return_value = {"date_et": "2026-11-20", "usd": "1000"}
            with self.assertRaisesRegex(ValueError, "expected exact Nasdaq close date"):
                dividends.refetch_close("COST-2026-11-24", mock_yields)
            fetch.return_value.update(date_et="2026-11-23", usd="1100")
            with self.assertRaisesRegex(ValueError, "does not reproduce"):
                dividends.refetch_close("COST-2026-11-24", mock_yields)
            fetch.return_value.update(usd="1000", source="Nasdaq test response")
            self.assertEqual(dividends.refetch_close("COST-2026-11-24", mock_yields), "Nasdaq test response")

    def test_report_marks_encode_pinned_values(self):
        chart = ElementTree.fromstring(render.figure(self.splits, self.dividends))
        text = [node.text for node in chart.findall("svg:text", NS)]
        self.assertIn("2 stock splits across 7 deployments", text)
        self.assertIn("All deployments adjusted on their ex-dates", text)
        self.assertEqual({row["event"] for row in self.splits}, {"SOXX-2026-11-05", "SNDK-2026-11-20"})
        self.assertIn("*SOXX Ondo BNB: 125 wei below 3:1.", text)
        self.assertIn("Ondo BNB oracle pause flag, sampled boundaries", text)
        self.assertIn("SOXX 17h 8m 9s · SNDK 15h 44m 25s", text)
        points = chart.findall("svg:circle", NS)
        self.assertEqual(len(points), 10)
        positions = [float(point.attrib["cx"]) for point in points]
        self.assertTrue(all(510 <= x <= 935 for x in positions))
        # SNDK Base at −9.5h, RHJ at the regular open, then the three Costco benchmarks.
        self.assertAlmostEqual(positions[3], 510 + 425 * 0.5 / 14)
        self.assertAlmostEqual(positions[1], 510 + 425 * 10 / 14)
        for position, bps in zip(positions[-3:], (191.27251, 195.21044, 196.64578)):
            self.assertAlmostEqual(position, 510 + 425 * (bps - 190) / 8, places=3)
        self.check_contrast(chart)

    def test_report_guards_axes_and_captions_follow_observations(self):
        splits = deepcopy(self.splits)
        flagged = next(row for row in splits if row["split_cross_product_residual"] == -125)
        flagged["split_cross_product_residual"] = -126
        flagged["selected_observation"]["after_paused"] = True
        chart = render.figure(splits, self.dividends)
        self.assertIn("126 wei below", chart)
        self.assertNotIn("SOXX 17h", chart)
        flagged["timing"]["seconds_from_ex_regular_open"] = 14401
        with self.assertRaisesRegex(ValueError, "Split timing value"):
            render.figure(splits, self.dividends)
        cash = deepcopy(self.dividends)
        cost = next(row for row in cash if row["target"] == "COST-2026-11-24-ondo-bnb")
        cost["observed_bps"] = "198.01"
        with self.assertRaisesRegex(ValueError, "Costco scenario value"):
            render.figure(self.splits, cash)

    def test_standalone_card_copy_contrast_and_alt(self):
        cards = render.cards(self.splits, self.dividends)
        drafts = (audit.ROOT / "posts/DRAFTS.md").read_text()
        self.assertEqual(set(cards), {"split-day", "coinbase-apple", "spyx-september", "xstocks-dividends"})
        self.assertIn("2 stock splits</text>", cards["split-day"])
        self.assertIn("7 deployments</text>", cards["split-day"])
        self.assertIn("70% of yield</text>", cards["xstocks-dividends"])
        self.assertIn("/blob/main/docs/RESULTS.md#xstocks-equity-dividend-checks", drafts)
        for name, source in cards.items():
            with self.subTest(card=name):
                chart = ElementTree.fromstring(source)
                visible_text = " ".join(node.text for node in chart.findall("svg:text", NS))
                words = re.findall(r"\b[\w]+(?:[’'][\w]+)*", visible_text)
                self.assertLessEqual(len(words), 20)
                self.assertEqual(chart.get("role"), "img")
                self.assertTrue(chart.find("svg:desc", NS).text)
                self.assertIn(f'![{chart.find("svg:desc", NS).text}](cards/{name}.png)', drafts)
                self.check_contrast(chart)

    def test_spyx_days_update_both_card_and_alt(self):
        rows = deepcopy(self.dividends)
        spyx = next(row for row in rows if row["target"] == "SPY-2026-09-18-xstocks-eth")
        spyx["timing"].update(ex_calendar_day_delta_et=44, pay_calendar_day_delta_et=2,
                              effective_et="2026-11-01T09:45:11-05:00")
        chart = ElementTree.fromstring(render.cards(self.splits, rows)["spyx-september"])
        self.assertIn("44 days after SPY’s ex-date", chart.find("svg:title", NS).text)
        self.assertIn("2 days after SPY paid · likely update", [node.text for node in chart.findall("svg:text", NS)])
        self.assertIn("November 1, 44 days after SPY’s ex-date and 2 days after SPY paid", chart.find("svg:desc", NS).text)

    def test_cards_use_their_own_product_observations(self):
        rows = deepcopy(self.dividends)
        by_key = {row["target"]: row for row in rows}
        coinbase_row = by_key["AAPL-2026-11-12-coinbase-base"]
        coinbase_row["ex_date_et"] = "2026-11-11"
        event = dict(dividends.public_event(coinbase_row["event"]), ex_date=coinbase_row["ex_date_et"])
        target = event["targets"][coinbase_row["target"]]
        observation = coinbase_row["selected_observation"]
        coinbase_row["timing"] = audit.timing(event, target, observation)
        by_key["COST-2026-11-24-ondo-bnb"]["expected_bps"] = None
        cards = render.cards(self.splits, rows)
        self.assertIn("4 of 6 matched", cards["xstocks-dividends"])
        self.assertIn("November 16 pay date, 5 days after the ex-date", cards["coinbase-apple"])
        by_key["COST-2026-11-24-xstocks-eth"]["selected_observation"]["after_wad"] += 10**14
        self.assertIn("3 of 6 matched", render.cards(self.splits, rows)["xstocks-dividends"])
        observation["effective_block_time"] = "2026-11-17T15:58:03Z"
        coinbase_row["timing"] = audit.timing(event, target, observation)
        with self.assertRaisesRegex(ValueError, "pay-date update"):
            render.cards(self.splits, rows)

    def check_contrast(self, chart):
        paper = chart.find("svg:rect", NS).get("fill")
        for node in chart.findall("svg:text", NS):
            self.assertGreaterEqual(contrast(node.get("fill"), paper), 4.5)
        for mark in chart.findall("svg:circle", NS):
            self.assertGreaterEqual(contrast(mark.get("stroke"), paper), 3)
            self.assertGreaterEqual(contrast(mark.get("fill"), mark.get("stroke")), 3)
