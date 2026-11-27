#!/usr/bin/env python3
"""Recompute report scenarios from published yields, with optional Nasdaq close verification."""

import argparse
from datetime import date, timedelta
from decimal import Decimal, localcontext
import json

import audit

EVIDENCE = audit.ROOT / "evidence"
HISTORICAL = EVIDENCE / "slice2/historical-results.ndjson"
CUTOFF = EVIDENCE / "repair/december-cutoff.ndjson"
SPY = "SPY-2026-09-18"
APPLE_PAY = "AAPL-2026-11-12-pay"
CLOSE_DATES = {
    "AAPL-2026-02-09": "2026-02-06",
    "AAPL-2026-05-11": "2026-05-08",
    "AAPL-2026-08-10": "2026-08-07",
    "AAPL-2026-11-12": "2026-11-11",
    "MSFT-2026-11-19": "2026-11-18",
    "COST-2026-11-24": "2026-11-23",
    APPLE_PAY: "2026-11-16",
}
BP = Decimal(10000)


def report_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def observed_dividends():
    return [
        row for path in (HISTORICAL, CUTOFF) for row in report_rows(path)
        if row["kind"] == "dividend" and row["status"] == "measured"
    ]


def reference_yields(rows):
    """Return prior and payment yields by event, excluding the stale SPY feed mark."""
    yields = {}
    for row in rows:
        if row["event"] == SPY:
            continue
        key = APPLE_PAY if row["target"] == "AAPL-2026-11-12-coinbase-base" else row["event"]
        value = Decimal(row["gross_yield_bps"])
        if not value.is_finite() or not 0 < value < BP:
            raise ValueError(f"Gross yield outside the scenario domain for {key}")
        if yields.setdefault(key, value) != value:
            raise ValueError(f"Inconsistent gross yield for {key}")
    return yields


def scenario(row, yields):
    """Use the same cash numerator under both denominator conventions."""
    event = row["event"]
    if event == SPY:
        return None
    product = row["product"]
    retained = {"ondo": Decimal("0.70"), "coinbase": Decimal("0.65"), "robinhood": Decimal("0.70")}.get(product)
    if product == "xstocks" and row["symbol"] in ("MSFT", "COST"):
        retained = Decimal("0.70")

    cum_gross = yields[event]
    # D / (P - D) = (D / P) / (1 - D / P). No source price is redistributed.
    ex_gross = cum_gross / (1 - cum_gross / BP)
    cum_net = cum_gross * retained if retained is not None else None
    ex_net = ex_gross * retained if retained is not None else None
    observation = row["selected_observation"]
    observed = audit.replay.bps(observation["before_wad"], observation["after_wad"])
    return {
        "gross": (cum_gross, ex_gross),
        "net": (cum_net, ex_net),
        "residual": (observed - cum_net, observed - ex_net) if cum_net is not None else (None, None),
    }


def fmt(value):
    if value is None:
        return "—"
    rounded = value.quantize(Decimal("0.00001"))
    return f"{rounded + Decimal(0):.5f}".replace("-", "−")


def scenario_table(rows):
    yields = reference_yields(rows)
    lines = [
        "| Deployment | Gross cum / ex | Conditional net cum / ex | Residual vs cum-close / ex-adjusted scenario |",
        "| --- | ---: | ---: | ---: |",
    ]
    deployments = {"coinbase": "Coinbase", "ondo": "Ondo", "robinhood": "RHJ", "xstocks": "xStocks"}
    for row in rows:
        name = f'{row["ex_date_et"][5:]} {row["symbol"]} {deployments[row["product"]]}'
        values = scenario(row, yields)
        cells = ["—"] * 3 if values is None else [
            " / ".join(map(fmt, pair)) if pair[0] is not None else "—" for pair in values.values()
        ]
        lines.append("| " + " | ".join([name, *cells]) + " |")
    return "\n".join(lines)


def refetch_close(key, yields):
    event_key = key.removesuffix("-pay")
    event = next(event for event in audit.load(audit.PUBLIC_CONFIG)["events"] if event["id"] == event_key)
    if key == APPLE_PAY:
        end, basis = event["pay_date"], "pay_date"
    else:
        end, basis = (date.fromisoformat(event["ex_date"]) - timedelta(days=1)).isoformat(), "pre_ex"
    close = audit.capture_close(event, {"fetch_close": basis}, audit.instant(end, 18))
    if close.get("date_et") != CLOSE_DATES[key]:
        raise ValueError(f"{key}: expected exact Nasdaq close date {CLOSE_DATES[key]}. "
                         f"{close.get('error', 'Provider returned a different date')}")
    with localcontext() as ctx:
        ctx.prec = 45
        actual = Decimal(event["gross_usd"]) * BP / Decimal(close["usd"])
        if audit.fmt(actual) != audit.fmt(yields[key]):
            raise ValueError(f"{key}: refreshed close does not reproduce the published gross yield")
    return close["source"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-close", choices=CLOSE_DATES, help="refetch one exact Nasdaq close")
    args = parser.parse_args()
    rows = observed_dividends()
    if args.live_close:
        try:
            source = refetch_close(args.live_close, reference_yields(rows))
        except ValueError as error:
            parser.exit(1, f"{error}\n")
        print(f"Matched {args.live_close} gross yield from {source}")
    else:
        print(scenario_table(rows))


if __name__ == "__main__":
    main()
