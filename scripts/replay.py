#!/usr/bin/env python3
"""Replay the pinned corporate-action evidence using keyless, read-only requests."""

import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from decimal import Decimal, localcontext
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "data" / "evidence"
EVIDENCE = CACHE / "slice1"
READ_METHODS = {
    "eth_call", "eth_chainId", "eth_getBlockByNumber", "eth_getLogs",
    "eth_getTransactionReceipt", "eth_getStorageAt",
}


def read_rpc(entry):
    request = entry["request"]
    if request["method"] not in READ_METHODS:
        raise ValueError(f"Unsupported RPC method: {request['method']}")
    http = Request(entry["url"], json.dumps(request).encode(),
                   headers={"Content-Type": "application/json", "User-Agent": "slice1-replay"})
    with urlopen(http, timeout=15) as response:
        payload = json.load(response)
    if payload.get("id") != request["id"] or payload.get("jsonrpc") != "2.0":
        raise ValueError("RPC response envelope does not match request")
    return payload


def project(entry, payload):
    if "error" in payload:
        error = payload["error"]
        return {"error": {key: error[key] for key in ("code", "data") if key in error}}
    method = entry["request"]["method"]
    result = payload["result"]
    if method == "eth_getBlockByNumber":
        return {key: result[key] for key in ("number", "hash", "parentHash", "timestamp")}
    if method == "eth_getTransactionReceipt":
        keys = ("blockHash", "blockNumber", "transactionHash", "status", "logs")
        return {key: result[key] for key in keys}
    return result


def words(data, count):
    if not data.startswith("0x") or len(data) != 2 + 64 * count:
        raise ValueError(f"Expected {count} ABI words, got {data!r}")
    return tuple(int(data[i:i + 64], 16) for i in range(2, len(data), 64))


def multiplier(entry, shape, *, allow_paused=False):
    data = entry["response"]["result"]
    fields = words(data, {"xstocks": 3, "ondo": 2, "single": 1}[shape])
    if not fields[0] or (shape == "ondo" and fields[1] not in (0, 1)):
        raise ValueError(f"Invalid multiplier response: {data!r}")
    if shape == "ondo" and fields[1] and not allow_paused:
        raise ValueError("Ondo oracle is paused at the sampled block")
    return fields[0]


def bps(before, after):
    if before <= 0 or after <= 0:
        raise ValueError("Multipliers must be positive")
    with localcontext() as context:
        context.prec = 45
        return Decimal(after - before) * 10_000 / Decimal(before)


def block_record(entries, label):
    return project(entries[label], entries[label]["response"])


def utc_time(unix):
    return datetime.fromtimestamp(unix, timezone.utc).isoformat().replace("+00:00", "Z")


def measure(entries, sample, *, allow_paused=False):
    before = multiplier(entries[sample["id"] + ".before"], sample["shape"], allow_paused=allow_paused)
    after = multiplier(entries[sample["id"] + ".after"], sample["shape"], allow_paused=allow_paused)
    previous = block_record(entries, sample["id"] + ".previous-block")
    block = block_record(entries, sample["id"] + ".effective-block")
    before_time = int(previous["timestamp"], 16)
    after_time = int(block["timestamp"], 16)
    if (block["parentHash"] != previous["hash"] or before_time > after_time
            or int(block["number"], 16) != int(previous["number"], 16) + 1):
        raise ValueError(f"Invalid block ancestry or time for {sample['id']}")
    for suffix, header in (("before", previous), ("after", block)):
        call = entries[sample["id"] + "." + suffix]["request"]
        other = entries[sample["id"] + ".after"]["request"]["params"][0]
        if call["params"] != [other, header["number"]]:
            raise ValueError(f"Call block mismatch for {sample['id']}.{suffix}")

    receipt = entries[sample["event"]]
    event = receipt["response"]["result"]
    if receipt["request"]["params"] != [event["transactionHash"]]:
        raise ValueError(f"Receipt request hash mismatch for {sample['id']}")
    log = event["logs"][sample["receipt_log"]]
    call_address = entries[sample["id"] + ".after"]["request"]["params"][0]["to"]
    topics = [sample["event_topic"]]
    if "asset_topic" in sample:
        topics.append(sample["asset_topic"])
    if (event["status"] != "0x1" or log.get("removed", False)
            or log["address"].lower() != call_address.lower() or log["topics"] != topics
            or any(log[key] != event[key] for key in ("blockHash", "blockNumber", "transactionHash"))):
        raise ValueError(f"Invalid update log for {sample['id']}")
    if sample["shape"] == "ondo":
        calldata = entries[sample["id"] + ".after"]["request"]["params"][0]["data"]
        if calldata.lower() != "0x0a562827" + sample["asset_topic"][2:].lower():
            raise ValueError("Ondo getter argument does not match indexed asset")
    previous_word, next_word, effective = sample["event_words"]
    expected = words(log["data"], sample["word_count"])
    if next_word is not None and expected[next_word] != after:
        raise ValueError(f"Log new value disagrees with state for {sample['id']}")
    if previous_word is not None and expected[previous_word] != before:
        raise ValueError(f"Log old value disagrees with state for {sample['id']}")
    effective_time = expected[effective] if effective is not None else None
    if effective_time and not before_time < effective_time <= after_time:
        raise ValueError(f"State blocks do not bracket effective timestamp for {sample['id']}")
    if not effective_time and event["blockHash"] != block["hash"]:
        raise ValueError(f"Immediate update is in the wrong block for {sample['id']}")
    if int(event["blockNumber"], 16) > int(block["number"], 16):
        raise ValueError(f"Update log follows the effective block for {sample['id']}")
    pause_flags = {}
    if allow_paused and sample["shape"] == "ondo":
        pause_flags = {suffix + "_paused": bool(words(entries[sample["id"] + "." + suffix]
                                                     ["response"]["result"], 2)[1])
                       for suffix in ("before", "after")}
    if sample.get("pause_start"):
        pause_flags.update(measure_pause(entries, sample, previous, before, pause_flags))
    return {
        **pause_flags,
        "product": sample["id"],
        "before_wad": before,
        "after_wad": after,
        "change_bps": format(bps(before, after), ".8f"),
        "log_tx": event["transactionHash"],
        "log_block": int(event["blockNumber"], 16),
        "log_block_hash": event["blockHash"],
        "effective_block": int(block["number"], 16),
        "effective_block_hash": block["hash"],
        "effective_block_time": utc_time(after_time),
        "event_effective_time": utc_time(effective_time) if effective_time else None,
    }


def measure_pause(entries, sample, before_update, old_value, flags):
    prefix = sample["id"] + "."
    prior = block_record(entries, prefix + "pause-before-block")
    paused = block_record(entries, prefix + "pause-start-block")
    if (not flags["before_paused"] or flags["after_paused"]
            or paused["parentHash"] != prior["hash"]
            or not int(prior["number"], 16) + 1 == int(paused["number"], 16) <= int(before_update["number"], 16)
            or not int(prior["timestamp"], 16) <= int(paused["timestamp"], 16) <= int(before_update["timestamp"], 16)):
        raise ValueError("Invalid pause-boundary blocks")
    update_call = entries[prefix + "after"]["request"]["params"][0]
    for suffix, block, flag in (("pause-before", prior, 0), ("pause-start", paused, 1)):
        entry = entries[prefix + suffix]
        if (entry["request"]["params"] != [update_call, block["number"]]
                or words(entry["response"]["result"], 2) != (old_value, flag)):
            raise ValueError("Invalid pause-boundary call")
    return {"pause_start_block": int(paused["number"], 16), "pause_start_block_hash": paused["hash"],
            "pause_start_time": utc_time(int(paused["timestamp"], 16))}


def verify_files():
    for line in (EVIDENCE / "SHA256SUMS").read_text().splitlines():
        expected, name = line.split(maxsplit=1)
        actual = hashlib.sha256((EVIDENCE / name).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"SHA-256 mismatch for {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="also verify pinned RPC results against public nodes")
    parser.add_argument("--rpc-prefix", help="live-check only labels beginning with this prefix")
    parser.add_argument("--commands", action="store_true", help="print exact curl commands")
    args = parser.parse_args()
    if args.rpc_prefix and not (args.live or args.commands):
        parser.error("--rpc-prefix requires --live or --commands")
    if not (EVIDENCE / "rpc.json").is_file():
        parser.error("original capture required; see docs/SOURCES.md or use scripts/verify_results.py")
    verify_files()
    bundle = json.loads((EVIDENCE / "rpc.json").read_text())
    entries = bundle["entries"]
    selected = {name: entry for name, entry in entries.items()
                if entry.get("replay", True) and name.startswith(args.rpc_prefix or "")}
    if (args.live or args.commands) and not selected:
        parser.error("No replayable RPC entries matched")
    if args.commands:
        from shlex import join

        for name, entry in selected.items():
            print(f"# {name}")
            print(join(["curl", "-sS", "--max-time", "15", "-H", "Content-Type: application/json",
                        "--data-binary", json.dumps(entry["request"], separators=(",", ":")), entry["url"]]))
        return 0

    if args.live:
        failures = []
        for name, entry in selected.items():
            try:
                wanted = project(entry, entry["response"])
                actual = project(entry, read_rpc(entry))
                if actual != wanted:
                    failures.append(f"{name}: result differs from snapshot")
            except (OSError, ValueError, KeyError) as error:
                failures.append(f"{name}: {error}")
        if failures:
            print("\n".join(failures), file=sys.stderr)
            return 1
        print(f"Matched {len(selected)} pinned RPC responses", file=sys.stderr)

    for sample in bundle["samples"]:
        print(json.dumps(measure(entries, sample)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
