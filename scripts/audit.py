#!/usr/bin/env python3
"""Discover corporate-action logs, pin adjacent state, and replay audit measurements."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, time, timedelta, timezone
from decimal import Decimal, localcontext
import hashlib
from io import BytesIO
import json
from pathlib import Path
import sys
from threading import Lock
from time import sleep
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from zipfile import BadZipFile, ZipFile
from zoneinfo import ZoneInfo

import replay

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = replay.CACHE / "slice2"
PUBLIC_CONFIG = ROOT / "evidence" / "slice2" / "events.json"
ET = ZoneInfo("America/New_York")
UTC = timezone.utc
RPC = {
    1: ("https://eth.drpc.org", "https://ethereum-rpc.publicnode.com"),
    # PublicNode serves BNB headers but omitted known historical logs in a control read.
    56: ("https://56.rpc.thirdweb.com", "https://56.rpc.thirdweb.com"),
    8453: ("https://base-rpc.publicnode.com", "https://base-rpc.publicnode.com"),
    4663: ("https://rpc.mainnet.chain.robinhood.com", "https://rpc.mainnet.chain.robinhood.com"),
}
ETH_ARCHIVE_FALLBACK = "https://1.rpc.thirdweb.com"
HINT_SECONDS = {1: 12, 56: .45, 8453: 2, 4663: .1}
# Keep log requests below public provider span limits.
CHUNK = {1: 5000, 56: 1000, 8453: 30000, 4663: 3000000}
ETH_LOGS = "https://eth.blockscout.com/api"
RHJ_ARCHIVE = "https://robinhood.rpc.pinax.network"
RHJ_ARCHIVE_LOCK = Lock()
ONDO_APPLIED = "0x099d73d6bfcc30d71c018b07224ab40835e5c15e321557a07c4fe2c272e87777"
MEASUREMENT_SPECS = {
    "xstocks": {
        "shape": "xstocks",
        "event_topic": "0x0fc82f15d800f52869be69bb6dec5615511ff09b246f46c6fe20618c2a845d20",
        "event_words": (None, 0, 1), "word_count": 2,
    },
    "coinbase": {
        "shape": "single",
        "event_topic": "0x2205df4534432b2f60654a3fdb48737ffdaf3e9edb1a498bd985bc026b15b055",
        "event_words": (0, 1, 2), "word_count": 3,
    },
    "robinhood": {
        "shape": "single",
        "event_topic": "0x2205df4534432b2f60654a3fdb48737ffdaf3e9edb1a498bd985bc026b15b055",
        "event_words": (0, 1, 2), "word_count": 3,
    },
    "ondo": {
        "shape": "ondo",
        "event_topic": "0xacf4cb25f16a3eeea932371aa43e3d44041d4f249c3287ffdb738ad9b7a79d8b",
        "event_words": (0, 1, None), "word_count": 2,
    },
}
BNB_HEADERS = "https://bsc-rpc.publicnode.com"
SPY_WORKBOOK = "https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx"
XLSX_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def public_json(url):
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=12) as response:
        return json.load(response)


def load(path):
    return json.loads(path.read_text())


def instant(day, hour=0, minute=0, zone=ET):
    return int(datetime.combine(date.fromisoformat(day), time(hour, minute), zone).timestamp())


def fmt(value):
    return format(value, ".8f") if value is not None else None


def amount(event, target, before=None, after=None):
    """Same-share denominations on dividends, whole-number ratio on splits."""
    observed = replay.bps(before, after) if before is not None else None
    expected = gross_yield = net = exact = withholding_only = split_residual = None
    basis = None
    with localcontext() as ctx:
        ctx.prec = 45
        if event["kind"] == "split":
            new_units, old_units = event["ratio"]
            expected = (Decimal(new_units) / old_units - 1) * 10000
            if before is not None:
                split_residual = after * old_units - before * new_units
                exact = split_residual == 0
            basis = "declared shares ratio"
        elif event.get("gross_usd") is not None:
            deductions = target.get("deductions")
            gross = Decimal(event["gross_usd"])
            if deductions is not None:
                retained = 1 - sum(Decimal(rate) for rate in deductions.values())
                net = gross * retained
            price = target.get("price", event.get("price"))
            derived_yield = target.get("derived_gross_yield_bps")
            if derived_yield is not None:
                gross_yield = Decimal(derived_yield)
            elif price is not None:
                gross_yield = gross * 10000 / Decimal(price["usd"])
            if gross_yield is not None:
                if target.get("known_withholding"):
                    withholding_only = gross_yield * (1 - Decimal(target["known_withholding"]))
                if net is not None:
                    expected = gross_yield * retained
                    basis = "stated-rate close comparator"
        return {
            "observed_bps": fmt(observed),
            "expected_bps": fmt(expected),
            "error_bps": fmt(observed - expected) if observed is not None and expected is not None else None,
            "expected_basis": basis,
            "gross_yield_bps": fmt(gross_yield),
            "observed_minus_gross_yield_bps": fmt(observed - gross_yield)
            if observed is not None and gross_yield is not None else None,
            "withholding_only_comparator_bps": fmt(withholding_only),
            "net_usd_per_underlying_share": str(net) if net is not None else None,
            "exact_split_ratio": exact,
            "split_cross_product_residual": split_residual,
        }


def timing(event, target, observation):
    ex = event["ex_date"]
    pay = event.get("pay_date")
    prior_day = (date.fromisoformat(ex) - timedelta(days=1)).isoformat()
    anchor = instant(ex, 9, 30)
    session = instant(prior_day, 20)
    effective = int(datetime.fromisoformat(observation["effective_block_time"]).timestamp())
    observed_et = datetime.fromtimestamp(effective, ET)
    promise = target.get("promise", {})
    deadline = promise.get("utc")
    if promise.get("rule") == "ondo_dividend_window":
        deadline = replay.utc_time(session + 600)
    if promise.get("rule") == "xstocks_guide":
        next_day = (date.fromisoformat(ex) + timedelta(days=1)).isoformat()
        deadline = replay.utc_time(instant(next_day, 0, 30, UTC))
    reference = int(datetime.fromisoformat(deadline).timestamp()) if deadline else None
    ex_delta = (observed_et.date() - date.fromisoformat(ex)).days
    pay_delta = (observed_et.date() - date.fromisoformat(pay)).days if pay else None
    reference_day = promise.get("date_et")
    if reference_day:
        day_verdict = "on_published_split_date" if observed_et.date().isoformat() == reference_day else "outside_published_split_date"
    elif promise.get("rule") == "ondo_dividend_window":
        day_verdict = ("within_documented_possible_halt_window" if session - 600 <= effective <= reference
                       else "outside_documented_possible_halt_window")
    elif promise.get("rule") == "xstocks_guide":
        scheduled = observation.get("event_effective_time") or observation.get("issuer_activation")
        day_verdict = ("schedule_matches_current_guide" if scheduled == deadline else "schedule_differs_from_current_guide"
                       if scheduled else "only_actual_block_available_for_guide_comparison")
    elif deadline:
        day_verdict = "matches_issuer_record_on_et_date" if datetime.fromtimestamp(reference, ET).date() == observed_et.date() else "differs_from_issuer_record_et_date"
    else:
        day_verdict = "no_documented_action_deadline"
    xstocks_guide = None
    if target["product"] == "xstocks" and event["kind"] == "dividend":
        guide_date = (date.fromisoformat(ex) + timedelta(days=1)).isoformat()
        guide = instant(guide_date, 0, 30, UTC)
        xstocks_guide = {"utc": replay.utc_time(guide), "seconds_from_reference": effective - guide}
    return {
        "effective_et": observed_et.isoformat(),
        "ex_calendar_day_delta_et": ex_delta,
        "pay_calendar_day_delta_et": pay_delta,
        "ex_day_verdict": "before_ex_date" if ex_delta < 0 else "on_ex_date" if ex_delta == 0 else "after_ex_date",
        "seconds_from_ex_regular_open": effective - anchor,
        "seconds_from_prior_calendar_day_20_et": effective - session,
        "reference_verdict": day_verdict,
        "rhj_cash_process_date_et": promise.get("process_date_et"),
        "xstocks_current_dividend_guide": xstocks_guide,
        "promise_reference_utc": deadline,
        "seconds_from_promise_reference": effective - reference if reference is not None else None,
        "seconds_from_contract_activation": (
            effective - int(datetime.fromisoformat(observation["event_effective_time"]).timestamp())
            if observation["event_effective_time"] else None
        ),
    }


class Reader:
    def __init__(self, chain):
        self.chain = chain
        self.entries = {}
        self.headers = {}

    def get(self, method, params, label=None, logs=False, url=None):
        primary = url or RPC[self.chain][int(logs)]
        candidates = [primary]
        if url is None and self.chain == 1 and not logs and ETH_ARCHIVE_FALLBACK not in candidates:
            candidates.append(ETH_ARCHIVE_FALLBACK)
        request = {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
        last_error = None
        for candidate in candidates:
            entry = {"url": candidate, "request": request}
            try:
                if candidate == RHJ_ARCHIVE:
                    with RHJ_ARCHIVE_LOCK:
                        payload = read_with_retry(entry)
                else:
                    payload = read_with_retry(entry)
                break
            except OSError as error:
                last_error = ValueError(f"{method} via {candidate}: {error}")
        else:
            raise last_error
        if "error" in payload or payload.get("result") is None:
            raise ValueError(f"{method} {params}: {payload.get('error', 'null result')}")
        result = replay.project(entry, payload)
        if label is not None:
            self.entries[label] = {**entry, "response": {**request_envelope(), "result": result}}
        return result

    def call(self, address, calldata, height, label):
        url = RHJ_ARCHIVE if self.chain == 4663 else None
        return self.get("eth_call", [{"to": address, "data": calldata}, hex(height)], label, url=url)

    def header(self, height, label=None):
        tag = hex(height) if isinstance(height, int) else height
        if label or tag not in self.headers:
            url = BNB_HEADERS if self.chain == 56 else None
            result = self.get("eth_getBlockByNumber", [tag, False], label, url=url)
            self.headers[tag] = result
        return self.headers[tag]

    def epoch(self, height):
        return int(self.header(height)["timestamp"], 16)

    def first_at(self, timestamp, top):
        """First block at/after timestamp, including chains with equal timestamps."""
        if self.epoch(top) < timestamp:
            return top + 1
        high = top
        low = max(0, high - max(1, int((self.epoch(high) - timestamp) / HINT_SECONDS[self.chain])))
        step = max(1, high - low)
        while low > 0 and self.epoch(low) >= timestamp:
            high = low
            low = max(0, low - step)
            step *= 2
        if low == 0 and self.epoch(low) >= timestamp:
            return 0
        while high - low > 1:
            start, end = self.epoch(low), self.epoch(high)
            guess = low + (high - low) * (timestamp - start) // (end - start)
            margin = max(1, (high - low) // 16)
            mid = min(high - margin, max(low + margin, guess))
            if self.epoch(mid) < timestamp:
                low = mid
            else:
                high = mid
        return high

    def logs(self, address, topics, start, end):
        for lo in range(start, end + 1, CHUNK[self.chain]):
            hi = min(lo + CHUNK[self.chain] - 1, end)
            label = f"logs.{lo}-{hi}"
            if topics[0] == ONDO_APPLIED:
                label += ".corporate-action-applied"
            if self.chain == 1:
                query = {"module": "logs", "action": "getLogs", "address": address,
                         "fromBlock": lo, "toBlock": hi, "topic0": topics[0]}
                if len(topics) == 2:
                    query.update(topic1=topics[1], topic0_1_opr="and")
                url = ETH_LOGS + "?" + urlencode(query)
                try:
                    body = public_json(url)
                    self.entries[label] = {"url": url, "response": body}
                    if body["status"] != "1" and body["message"] != "No logs found":
                        raise ValueError(f"Blockscout log scan failed: {body['message']}")
                    if len(body["result"]) >= 1000:
                        raise ValueError("Blockscout result may be truncated")
                    yield from body["result"]
                except (OSError, ValueError) as error:
                    self.entries[label + ".explorer-error"] = {"url": url, "error": str(error)}
                    for start in range(lo, hi + 1, 1000):
                        stop = min(start + 999, hi)
                        params = [{"address": address, "topics": topics,
                                   "fromBlock": hex(start), "toBlock": hex(stop)}]
                        yield from self.get("eth_getLogs", params, f"{label}.{start}-{stop}",
                                            url="https://1.rpc.thirdweb.com")
                continue
            yield from self.rpc_logs(address, topics, lo, hi, label)

    def rpc_logs(self, address, topics, lo, hi, label):
        params = [{"address": address, "topics": topics, "fromBlock": hex(lo), "toBlock": hex(hi)}]
        try:
            logs = self.get("eth_getLogs", params, label, logs=True)
        except ValueError as error:
            message = str(error).lower()
            if not any(hint in message for hint in ("range", "too many results", "response size")):
                raise
            if lo == hi:
                raise
        else:
            if len(logs) < 1000:
                yield from logs
                return
            if lo == hi:
                raise ValueError("Single-block log result may be truncated")
        mid = (lo + hi) // 2
        for start, end in ((lo, mid), (mid + 1, hi)):
            yield from self.rpc_logs(address, topics, start, end, f"{label}.{start}-{end}")


def read_with_retry(entry):
    for delay in (1, 3, 7, None):
        try:
            payload = replay.read_rpc(entry)
        except HTTPError as error:
            error.close()
            if delay is None or error.code not in (429, 500, 502, 503, 504):
                raise
            retry_after = (error.headers or {}).get("Retry-After", "")
            sleep(max(delay, min(int(retry_after), 15)) if retry_after.isdecimal() else delay)
        else:
            error = payload.get("error", {})
            message = error.get("message", "").lower()
            limited = error.get("code") == 429 or any(term in message for term in ("rate limit", "too many requests"))
            if delay is None or not limited:
                return payload
            sleep(delay)


def request_envelope():
    return {"jsonrpc": "2.0", "id": 1}


def windows(event, target):
    ex = instant(event["ex_date"])
    if "scan_utc" in target:
        out = [tuple(int(datetime.fromisoformat(s).timestamp()) for s in bounds)
               for bounds in target["scan_utc"]]
        if not target.get("append_pay_window"):
            return out
    else:
        out = [(ex - 30 * 3600, ex + 52 * 3600)]
    if event.get("pay_date") and target["product"] in ("coinbase", "robinhood", "xstocks"):
        pay = instant(event["pay_date"])
        late = (pay - 24 * 3600, pay + 72 * 3600)
        if late[0] <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], late[1]))
        else:
            out.append(late)
    return out


def measurement_spec(target):
    return MEASUREMENT_SPECS[target["product"]]


def same_log(receipt_log, discovered):
    keys = ("address", "data", "transactionHash")
    return (all(receipt_log[key].lower() == discovered[key].lower() for key in keys)
            and all(int(receipt_log[key], 16) == int(discovered[key], 16) for key in ("blockNumber", "logIndex"))
            and receipt_log["topics"] == [topic for topic in discovered["topics"] if topic])


def pin_issuer_activation(reader, target, top):
    """Independent state-only corroboration of a dated xStocks issuer record."""
    trigger = int(datetime.fromisoformat(target["issuer_activation"]).timestamp())
    height = reader.first_at(trigger, top)
    if height > top:
        return None
    reader.header(height - 1, "issuer.previous-block")
    reader.header(height, "issuer.effective-block")
    for suffix, number in (("before", height - 1), ("after", height)):
        reader.get("eth_call", [{"to": target["address"], "data": "0x2b63c300"}, hex(number)], "issuer." + suffix)
    return True


def issuer_observation(bundle, target):
    entries = bundle["entries"]
    previous = replay.block_record(entries, "issuer.previous-block")
    current = replay.block_record(entries, "issuer.effective-block")
    trigger = int(datetime.fromisoformat(target["issuer_activation"]).timestamp())
    prior_time = int(previous["timestamp"], 16)
    current_time = int(current["timestamp"], 16)
    if (not prior_time < trigger <= current_time or current["parentHash"] != previous["hash"]
            or int(current["number"], 16) != int(previous["number"], 16) + 1):
        raise ValueError("State-only pins do not bracket issuer activation")
    states = []
    for key, header in (("before", previous), ("after", current)):
        entry = entries["issuer." + key]
        request = [{"to": target["address"], "data": "0x2b63c300"}, header["number"]]
        if entry["request"]["params"] != request:
            raise ValueError("State-only call targets do not match its pin")
        states.append(replay.multiplier(entry, "xstocks"))
    if states[0] == states[1]:
        raise ValueError("Multiplier did not change at issuer activation")
    return {"before_wad": states[0], "after_wad": states[1], "change_bps": fmt(replay.bps(*states)),
            "effective_block": int(current["number"], 16), "effective_block_hash": current["hash"],
            "effective_block_time": replay.utc_time(current_time), "event_effective_time": None,
            "issuer_activation": target["issuer_activation"]}


def discover(event, target, as_of):
    reader = Reader(target["chain"])
    result = {"entries": reader.entries, "samples": [], "windows": [], "status": "pending"}
    try:
        ranges = windows(event, target)
        if as_of < ranges[0][0]:
            return result
        if int(reader.get("eth_chainId", [], "chain-id"), 16) != reader.chain:
            raise ValueError("RPC is on the wrong chain")
        head = reader.header("latest")  # Only numeric blocks enter the capture.
        tip = int(head["number"], 16) - 32
        if tip < 1:
            raise ValueError("No confirmed search tip")
        top = min(tip, reader.first_at(as_of + 1, tip) - 1)
        reader.header(top, "search-tip")
        top_time = reader.epoch(top)
        shape = measurement_spec(target)
        emitter = target.get("oracle", target["address"])
        asset = target["address"][2:].lower().zfill(64)
        topic_types = {shape["event_topic"]: shape}
        calldata = {"xstocks": "0x2b63c300", "coinbase": "0xa60bf13d", "robinhood": "0xa60bf13d",
                    "ondo": "0x0a562827" + asset}[target["product"]]
        if shape["shape"] == "ondo":
            topic_types[ONDO_APPLIED] = {**shape, "event_topic": ONDO_APPLIED}
        indexed = ["0x" + asset] if shape["shape"] == "ondo" else []
        found = {}
        for start, end in ranges:
            if start > top_time:
                continue
            lo = reader.first_at(start, top)
            hi = min(top, reader.first_at(end + 1, top) - 1)
            topic_filters = [list(topic_types)] if reader.chain == 56 else list(topic_types)
            for topic in topic_filters:
                for log in reader.logs(emitter, [topic, *indexed], lo, hi):
                    found[(log["transactionHash"], int(log["logIndex"], 16))] = log
            result["windows"].append({"from": replay.utc_time(start), "through": replay.utc_time(min(end, top_time)),
                                      "first_block": lo, "last_block": hi})
        deferred = False
        for index, log in enumerate(sorted(found.values(), key=lambda log: (
                int(log["blockNumber"], 16), int(log["logIndex"], 16)))):
            label = f"change{index}"
            event_block = int(log["blockNumber"], 16)
            shape = topic_types[log["topics"][0]]
            _, _, effective_word = shape["event_words"]
            if effective_word is None:
                height = event_block
            else:
                effective = replay.words(log["data"], shape["word_count"])[effective_word]
                height = reader.first_at(effective, top) if effective else event_block
                if height > top:
                    deferred = True
                    continue
            reader.header(height - 1, label + ".previous-block")
            reader.header(height, label + ".effective-block")
            reader.header(event_block, label + ".log-block")
            for suffix, number in (("before", height - 1), ("after", height)):
                reader.call(emitter, calldata, number, label + "." + suffix)
            tx = reader.get("eth_getTransactionReceipt", [log["transactionHash"]], label + ".receipt")
            receipt_log = next(i for i, entry in enumerate(tx["logs"]) if same_log(entry, log))
            spec = {**shape, "id": label, "event": label + ".receipt", "receipt_log": receipt_log}
            if indexed:
                spec["asset_topic"] = indexed[0]
            if target.get("pause_start_block") and shape["event_topic"] == ONDO_APPLIED:
                pause = target["pause_start_block"]
                for suffix, number in (("pause-before", pause - 1), ("pause-start", pause)):
                    reader.header(number, label + "." + suffix + "-block")
                    reader.call(emitter, calldata, number, label + "." + suffix)
                spec["pause_start"] = True
            result["samples"].append(spec)
        if target.get("issuer_activation") and not choose_observation(observations(result), target):
            if pin_issuer_activation(reader, target, top):
                result["status"] = "issuer_state"
                return result
        result["status"] = ("candidates" if result["samples"] else "scheduled" if deferred else
                            "window_open" if top_time < max(end for _, end in ranges) else "no_update_in_windows")
    except (OSError, ValueError, KeyError, StopIteration) as error:
        result["status"] = "unresolved"
        result["error"] = str(error) or type(error).__name__
        if target.get("issuer_activation") and "search-tip" in reader.entries:
            try:
                if pin_issuer_activation(reader, target, top):
                    result["status"] = "issuer_state"
            except (OSError, ValueError, KeyError) as fallback_error:
                result["error"] += f"; issuer state fallback: {fallback_error}"
    return result


def observations(bundle):
    entries = bundle["entries"]
    output = []
    for spec in bundle["samples"]:
        try:
            row = replay.measure(entries, spec, allow_paused=True)
            if spec["id"] + ".log-block" in entries:
                header = replay.block_record(entries, spec["id"] + ".log-block")
                if row["log_block_hash"] != header["hash"]:
                    raise ValueError("Receipt and log block hash disagree")
                row["log_time"] = replay.utc_time(int(header["timestamp"], 16))
            output.append(row)
        except (KeyError, ValueError) as error:
            receipt = entries.get(spec["event"], {}).get("response", {}).get("result", {})
            output.append({"invalid_candidate": str(error), "log_tx": receipt.get("transactionHash")})
    return output


def choose_observation(matches, target):
    valid = [row for row in matches if "invalid_candidate" not in row]
    activation = target.get("issuer_activation")
    if activation:
        valid = [row for row in valid
                 if (row.get("event_effective_time") or row.get("issuer_activation")) == activation]
    if target.get("attribution_window_utc"):
        start, end = map(datetime.fromisoformat, target["attribution_window_utc"])
        valid = [row for row in valid if start <= datetime.fromisoformat(row["effective_block_time"]) <= end]
    transitions = {(row["effective_block_hash"], row["before_wad"], row["after_wad"]) for row in valid}
    if len(transitions) == 1:
        # A scheduler can replace or re-emit terms before one state transition.
        return valid[-1]
    return None


def capture_close(event, target, as_of):
    if not target.get("fetch_close"):
        return None
    basis = target["fetch_close"]
    ex = date.fromisoformat(event["ex_date"])
    end = (date.fromisoformat(event["pay_date"]) if basis == "pay_date" else ex - timedelta(days=1))
    start = end - timedelta(days=6)
    # Partial-day closes are unsuitable. A later run will fill the row.
    if as_of < instant(end.isoformat(), 18):
        return None
    query = urlencode({"assetclass": event.get("asset_class", "stocks"),
                       "fromdate": start, "todate": end, "limit": 10})
    url = f"https://api.nasdaq.com/api/quote/{event['symbol']}/historical?{query}"
    try:
        body = public_json(url)
        data = body.get("data") or {}
        status = body.get("status") or {}
        if status.get("rCode", 200) != 200:
            return {"source": url, "error": f"Nasdaq status {status['rCode']}: {status.get('bCodeMessage')}"}
        rows = (data.get("tradesTable") or {}).get("rows") or []
        valid = [(datetime.strptime(row["date"], "%m/%d/%Y").date(), row) for row in rows]
        earliest = end if basis == "pay_date" else start
        valid = [(day, row) for day, row in valid if earliest <= day <= end]
        if valid:
            day, row = max(valid, key=lambda item: item[0])
            close = row["close"].lstrip("$").replace(",", "")
            if Decimal(close) > 0:
                return {"date_et": day.isoformat(), "usd": close, "row": row, "source": url,
                        "unit": "USD per underlying share", "kind": "US regular session closing-price comparator"}
        return {"source": url, "error": "No usable close"}
    except (OSError, KeyError, TypeError, ValueError, ArithmeticError) as error:
        return {"source": url, "error": str(error)}


def spy_distribution(workbook, ex_date):
    with ZipFile(BytesIO(workbook)) as archive:
        shared = ElementTree.fromstring(archive.read("xl/sharedStrings.xml"))
        strings = ["".join(text.text or "" for text in entry.iter(XLSX_NS + "t")) for entry in shared]
        sheet = ElementTree.fromstring(archive.read("xl/worksheets/sheet1.xml"))
    desired = date.fromisoformat(ex_date).strftime("%m/%d/%Y")
    found = []
    for row in sheet.iter(XLSX_NS + "row"):
        cells = {}
        for cell in row:
            value = cell.findtext(XLSX_NS + "v")
            if value is not None:
                key = cell.attrib["r"].rstrip("0123456789")
                cells[key] = strings[int(value)] if cell.get("t") == "s" else value
        if cells.get("B") == "SPY" and cells.get("C") == "78462F103" and cells.get("D") == desired:
            found.append({"row": row.attrib["r"], "cells": cells})
    if len(found) > 1:
        raise ValueError("Multiple State Street records for SPY on the same ex-date")
    return found[0] if found else None


def capture_distribution(event, as_of):
    if not event.get("schedule_only") or as_of < instant(event["ex_date"]) - 2 * 86400:
        return None
    try:
        request = Request(SPY_WORKBOOK, headers={"User-Agent": "Mozilla/5.0"})
        with urlopen(request, timeout=12) as response:
            workbook = response.read(4_000_001)
        if len(workbook) > 4_000_000:
            raise ValueError("Distribution workbook exceeded download bound")
        row = spy_distribution(workbook, event["ex_date"])
        capture = {"source": SPY_WORKBOOK, "sha256": hashlib.sha256(workbook).hexdigest(), "row": row}
        if row and Decimal(row["cells"]["G"]) > 0:
            capture["gross_usd"] = row["cells"]["G"]
        return capture
    except (OSError, KeyError, ValueError, ArithmeticError, BadZipFile, ElementTree.ParseError) as error:
        return {"source": SPY_WORKBOOK, "error": str(error)}


def feed_prices(target, observation, as_of):
    """Sample price rounds on Ethereum at the multiplier boundary and ~30 min later."""
    reader = Reader(target["chain"])
    effective = observation["effective_block"]
    for point, height in (("before", effective - 1), ("after", effective), ("later", effective + 150)):
        try:
            if reader.epoch(height) > as_of:
                continue
            reader.header(height, point + ".block")
        except (OSError, ValueError, KeyError) as error:
            reader.entries[point + ".error"] = str(error)
            continue
        for feed, address in target["feeds"]["addresses"].items():
            try:
                for name, selector in (("decimals", "0x313ce567"), ("round", "0xfeaf968c")):
                    reader.get("eth_call", [{"to": address, "data": selector}, hex(height)],
                               f"{point}.{feed}.{name}")
            except (OSError, ValueError, KeyError) as error:
                reader.entries[f"{point}.{feed}.error"] = str(error)
    return reader.entries


def price_path(target, observation, entries):
    if not entries:
        return None
    output = {}
    with localcontext() as ctx:
        ctx.prec = 45
        for point in ("before", "after", "later"):
            block = entries.get(point + ".block")
            if block is None:
                if point + ".error" in entries:
                    output[point] = {"error": entries[point + ".error"]}
                continue
            header = block["response"]["result"]
            if point == "after" and header["hash"] != observation["effective_block_hash"]:
                raise ValueError("Price and multiplier effective block hashes disagree")
            when = int(header["timestamp"], 16)
            point_data = output[point] = {"block": int(header["number"], 16), "block_hash": header["hash"],
                                          "block_time_utc": replay.utc_time(when), "feeds": {}}
            for feed in target["feeds"]["addresses"]:
                label = f"{point}.{feed}"
                entry = entries.get(label + ".round")
                if entry is None:
                    point_data["feeds"][feed] = {"error": entries.get(label + ".error")}
                    continue
                raw = entry["response"]["result"]
                try:
                    decimals, = replay.words(entries[label + ".decimals"]["response"]["result"], 1)
                    round_id, answer, _, updated, answered_in_round = replay.words(raw, 5)
                except ValueError as error:
                    point_data["feeds"][feed] = {"error": str(error)}
                    continue
                if 0 < answer < (1 << 255) and 0 < updated <= when and decimals <= 36:
                    point_data["feeds"][feed] = {"price_usd": str(Decimal(answer).scaleb(-decimals)),
                                                 "round_id": str(round_id), "answered_in_round": str(answered_in_round),
                                                 "updated_at": replay.utc_time(updated), "age_seconds": when - updated}
                else:
                    point_data["feeds"][feed] = {"error": "Invalid or uninitialized round"}
            underlying = point_data["feeds"].get("underlying", {}).get("price_usd")
            if point != "later" and underlying:
                wad = observation["before_wad" if point == "before" else "after_wad"]
                point_data["formula_usd_per_raw_token"] = fmt(Decimal(underlying) * wad / 10**18)
                calculated = point_data["feeds"].get("calculated", {}).get("price_usd")
                if calculated:
                    implied = Decimal(underlying) * wad / 10**18
                    point_data["calculated_minus_formula_bps"] = fmt((Decimal(calculated) / implied - 1) * 10000)
    return output


def report(config, captures):
    rows = []
    slice1 = None
    for event in config["events"]:
        distribution = captures.get("distributions", {}).get(event["id"])
        if distribution and distribution.get("gross_usd"):
            event = {**event, "gross_usd": distribution["gross_usd"]}
        for key, target in event["targets"].items():
            if captures.get("selection") is not None and key not in captures["selection"]:
                continue
            evidence = captures["targets"].get(key)
            if captures.get("scan_override_utc"):
                target = {**target, "scan_utc": [captures["scan_override_utc"]], "append_pay_window": False}
            pinned = target.get("slice1")
            if pinned:
                if slice1 is None:
                    slice1 = load(replay.EVIDENCE / "rpc.json")
                sample = next(s for s in slice1["samples"] if s["id"] == pinned)
                matches = [replay.measure(slice1["entries"], sample)]
                status, detail = "measured", "slice 1 issuer or calendar attribution"
            elif evidence:
                matches = observations(evidence)
                status, detail = evidence["status"], evidence.get("error")
                if status == "issuer_state":
                    try:
                        matches.append(issuer_observation(evidence, target))
                        status = "measured"
                        detail = target["attribution"] + "; adjacent state; log unavailable" + (f": {detail}" if detail else "")
                    except (KeyError, ValueError) as error:
                        status, detail = "unresolved", str(error)
                if status == "candidates":
                    candidate = choose_observation(matches, target)
                    if candidate is None:
                        status = "ambiguous_or_invalid"
                    elif target.get("attribution") and (
                        (candidate["after_wad"] > candidate["before_wad"] and event["kind"] == "dividend")
                        or (candidate["after_wad"] != candidate["before_wad"] and event["kind"] == "split")
                    ):
                        status, detail = "measured", target["attribution"]
                    else:
                        status, detail = "unattributed_candidate", "State transition preserved; event attribution unconfirmed"
            else:
                matches, status, detail = [], "queued", None
            observed = choose_observation(matches, target) if status == "measured" else {}
            pending_candidate = choose_observation(matches, target) if status == "unattributed_candidate" else None
            fetched_close = captures.get("closes", {}).get(key)
            if fetched_close and "usd" in fetched_close:
                target = {**target, "price": fetched_close}
            rows.append({"event": event["id"], "symbol": event["symbol"], "kind": event["kind"],
                         "ex_date_et": event["ex_date"], "pay_date_et": event.get("pay_date"),
                         "target": key, "product": target["product"], "chain_id": target["chain"],
                         "contract": target["address"], "oracle_contract": target.get("oracle"),
                         "capture_as_of_utc": captures.get("as_of"),
                         "status": status, "attribution_or_error": detail,
                         "searched_windows": evidence["windows"] if evidence else [],
                         "planned_windows": [{"from": replay.utc_time(start), "through": replay.utc_time(end)}
                                             for start, end in windows(event, target)],
                         "gross_usd_per_underlying_share": event.get("gross_usd"),
                         "distribution_capture": distribution,
                         "price_comparator": target.get("price", event.get("price")),
                         "price_capture_error": fetched_close.get("error") if fetched_close else None,
                         "deductions_of_gross": target.get("deductions"), "promise": target.get("promise"),
                         "known_withholding_with_unknown_costs": target.get("known_withholding"),
                         "offering_terms": target.get("terms"),
                         "ratio_new_to_old": event["ratio"], "issuer_notice": event["issuer"],
                         "exchange_notice": event["exchange"], "record_date_et": event["record_date"],
                         "position_units": "underlying shares per raw token or internal share",
                         **amount(event, target, observed.get("before_wad"), observed.get("after_wad")),
                         "timing": timing(event, target, observed) if observed else None,
                         "ondo_price_path": price_path(target, observed, captures.get("feeds", {}).get(key))
                         if observed and target.get("feeds") else None,
                         "selected_observation": observed or None, "candidates": matches,
                         "unattributed_candidate_diagnostics": {
                             **amount(event, target, pending_candidate["before_wad"], pending_candidate["after_wad"]),
                             "timing": timing(event, target, pending_candidate),
                             "ondo_price_path": price_path(target, pending_candidate, captures.get("feeds", {}).get(key))
                             if target.get("feeds") else None,
                         } if pending_candidate else None})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["replay", "capture"])
    parser.add_argument("--group", choices=["historical", "december", "earlier_2026"], default="historical")
    parser.add_argument("--target", action="append", help="limit capture to explicit target key (repeatable)")
    parser.add_argument("--as-of", help="ISO instant with timezone; defaults to current UTC")
    parser.add_argument("--snapshot", type=Path)
    parser.add_argument("--scan-utc", nargs=2, metavar=("START", "END"),
                        help="override the scan window for a targeted live capture")
    args = parser.parse_args()
    original_config = EVIDENCE / "events.json"
    config = load(PUBLIC_CONFIG)
    if original_config.is_file():
        # Keep the original replay inputs, including comparators, while exposing later public targets and events.
        public_events = config["events"]
        public_targets = {event["id"]: event["targets"] for event in public_events}
        config = load(original_config)
        existing_ids = {event["id"] for event in config["events"]}
        for event in config["events"]:
            for key, target in public_targets.get(event["id"], {}).items():
                event["targets"].setdefault(key, target)
        for event in public_events:
            if event["id"] not in existing_ids:
                config["events"].append(event)
    if args.mode == "capture":
        if not args.snapshot:
            parser.error("capture requires --snapshot")
        if args.snapshot.exists():
            parser.error("capture requires a new snapshot path")
        at = datetime.fromisoformat(args.as_of) if args.as_of else datetime.now(UTC)
        if at.utcoffset() is None or at > datetime.now(UTC):
            parser.error("--as-of must be a timezone-qualified, elapsed instant")
        as_of = int(at.timestamp())
        jobs = [(event, key, target) for event in config["events"] if args.group in event["groups"]
                for key, target in event["targets"].items() if not args.target or key in args.target]
        if not jobs or (args.target and set(args.target) != {key for _, key, _ in jobs}):
            parser.error("target selection is empty or does not match the group")
        if any(target.get("slice1") for _, _, target in jobs) and not (replay.EVIDENCE / "rpc.json").is_file():
            parser.error("some targets need the original slice 1 capture; use --target or scripts/verify_results.py")
        if args.scan_utc:
            dates = [datetime.fromisoformat(value) for value in args.scan_utc]
            if len(jobs) != 1 or any(value.utcoffset() is None for value in dates) or dates[0] > dates[1]:
                parser.error("--scan-utc requires one target and two ordered, timezone-qualified instants")
            event, key, target = jobs[0]
            if target.get("slice1"):
                parser.error("--scan-utc requires a live discovery target")
            jobs = [(event, key, {**target, "scan_utc": [args.scan_utc], "append_pay_window": False})]
        bundle = {"as_of": replay.utc_time(as_of), "selection": [key for _, key, _ in jobs],
                  "targets": {}, "closes": {}, "feeds": {}, "distributions": {},
                  "scan_override_utc": args.scan_utc}
        with ThreadPoolExecutor(max_workers=3) as pool:
            tasks = {key: pool.submit(discover, event, target, as_of)
                     for event, key, target in jobs if not target.get("slice1")}
            for key, task in tasks.items():
                bundle["targets"][key] = task.result()
            prices = {key: pool.submit(capture_close, event, target, as_of)
                      for event, key, target in jobs if target.get("fetch_close")}
            for key, task in prices.items():
                bundle["closes"][key] = task.result()
            distributions = {event["id"]: event for event, _, _ in jobs if event.get("schedule_only")}
            for key, event in distributions.items():
                bundle["distributions"][key] = capture_distribution(event, as_of)
            by_key = {key: target for _, key, target in jobs}
            feeds = {}
            for row in report(config, bundle):
                target = by_key[row["target"]]
                if not target.get("feeds"):
                    continue
                candidate = row["selected_observation"]
                if row["status"] == "unattributed_candidate":
                    candidate = choose_observation(row["candidates"], target)
                if candidate:
                    feeds[row["target"]] = pool.submit(feed_prices, target, candidate, as_of)
            for key, task in feeds.items():
                bundle["feeds"][key] = task.result()
        args.snapshot.parent.mkdir(parents=True, exist_ok=True)
        with args.snapshot.open("x") as output:
            output.write(json.dumps(bundle, indent=2) + "\n")
    elif args.scan_utc:
        parser.error("--scan-utc requires capture")
    elif args.snapshot:
        bundle = load(args.snapshot)
        if args.group == "earlier_2026":
            targets = {key for event in config["events"] if args.group in event["groups"]
                       for key in event["targets"]}
            if not bundle.get("selection") or not set(bundle["selection"]) <= targets:
                parser.error("snapshot targets do not match the earlier_2026 group")
    elif args.group == "earlier_2026":
        parser.error("earlier_2026 replay requires --snapshot; use scripts/verify_results.py for committed results")
    elif args.group == "december":
        selection = [key for event in config["events"] if "december" in event["groups"] for key in event["targets"]]
        bundle = {"selection": selection, "targets": {}}
    else:
        if not (EVIDENCE / "historical-rpc.json").is_file():
            parser.error("original capture required; see docs/SOURCES.md or use scripts/verify_results.py")
        bundle = load(EVIDENCE / "historical-rpc.json")
        for name in ("ondo-splits", "spy-xstocks"):
            addition = load(replay.CACHE / "repair" / (name + ".json"))
            bundle["selection"].extend(addition["selection"])
            bundle["targets"].update(addition["targets"])
    rows = report(config, bundle)
    for row in rows:
        print(json.dumps(row))
    return 1 if any(row["status"] == "unresolved" for row in rows) else 0


if __name__ == "__main__":
    sys.exit(main())
