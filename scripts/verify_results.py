#!/usr/bin/env python3
"""Check the published arithmetic and optionally reacquire one row's onchain evidence."""

import argparse
import json
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

import audit
import replay

EVIDENCE = replay.ROOT / "evidence"
REPORTS = (
    "slice2/historical-results.ndjson",
    "apple-followup/results.ndjson",
    "slice2/december-queue.ndjson",
    "slice3/november-rhj-results.ndjson",
    "repair/december-cutoff.ndjson",
    "earlier-2026/results.ndjson",
    "december-interim/results.ndjson",
)


def check_row(row, event, target):
    observation = row["selected_observation"]
    if observation is None:
        if row["status"] == "measured" or row["observed_bps"] is not None:
            raise ValueError("Missing observation")
        return
    before, after = observation["before_wad"], observation["after_wad"]
    if row["status"] != "measured" or row["observed_bps"] != audit.fmt(replay.bps(before, after)):
        raise ValueError("Observation arithmetic mismatch")
    if row["timing"] != audit.timing(event, target, observation):
        raise ValueError("Timing mismatch")
    if row["kind"] == "split":
        amount = audit.amount(event, target, before, after)
        for field in ("exact_split_ratio", "split_cross_product_residual", "expected_bps", "error_bps"):
            if row[field] != amount[field]:
                raise ValueError(f"Split arithmetic mismatch in {field}")
    elif target.get("derived_gross_yield_bps") is not None:
        amount = audit.amount(event, target, before, after)
        for field in ("gross_yield_bps", "expected_bps", "error_bps", "withholding_only_comparator_bps"):
            if row[field] != amount[field]:
                raise ValueError(f"Dividend arithmetic mismatch in {field}")


def live_check(key, recipe, expected):
    entries = {}
    for label, request in recipe["requests"].items():
        response = replay.read_rpc(request)
        if "error" in response or response.get("result") is None:
            raise ValueError("Provider did not return the historical result")
        projected = {"jsonrpc": "2.0", "id": response["id"], "result": replay.project(request, response)}
        entries[label] = {**request, "response": projected}
    if "issuer" in recipe:
        fresh = audit.issuer_observation({"entries": entries}, recipe["issuer"])
    else:
        fresh, = audit.observations({"entries": entries, "samples": [recipe["sample"]]})
    if any(fresh.get(field) != value for field, value in expected.items()):
        raise ValueError("Fresh state, header or receipt differs from the published observation")
    directory = replay.ROOT / "data" / "fresh"
    directory.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode="w", prefix=key + "-", suffix=".json", dir=directory, delete=False) as stream:
        json.dump({"target": key, "entries": entries, "observation": fresh}, stream, indent=2)
        stream.write("\n")
    print(f"Matched live chain evidence for {key}. Saved data/fresh/{Path(stream.name).name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", metavar="TARGET", help="check one explicit target against public historical RPC")
    args = parser.parse_args()
    config = audit.load(audit.PUBLIC_CONFIG)
    targets = {key: (event, target) for event in config["events"] for key, target in event["targets"].items()}
    pins = audit.load(EVIDENCE / "rpc-requests.json")
    measured = {}
    for path in REPORTS:
        rows = [json.loads(line) for line in (EVIDENCE / path).read_text().splitlines()]
        for row in rows:
            key = row["target"]
            try:
                check_row(row, *targets[key])
            except (KeyError, ValueError) as error:
                parser.exit(1, f"{path} ({key}): {error}\n")
            if row["selected_observation"] is not None:
                measured[key] = row["selected_observation"]
        print(f"{path}: {len(rows)} rows checked")
    if measured.keys() != pins.keys():
        parser.exit(1, "Published observations and request pins differ\n")
    if args.live:
        if args.live not in pins:
            parser.error("live target must be a measured key in evidence/rpc-requests.json")
        try:
            live_check(args.live, pins[args.live], measured[args.live])
        except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
            print(f"Live verification failed ({type(error).__name__}). Exact historical availability varies by provider.",
                  file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
