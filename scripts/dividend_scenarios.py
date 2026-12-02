#!/usr/bin/env python3
"""Recompute dividend scenarios or check a close against the published gross yield."""

import argparse
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP, localcontext
import json

import audit

EVIDENCE = audit.ROOT / "evidence"
HISTORICAL = EVIDENCE / "slice2/historical-results.ndjson"
APPLE_HISTORY = EVIDENCE / "apple-followup/results.ndjson"
CUTOFF = EVIDENCE / "repair/december-cutoff.ndjson"
EARLIER_2026 = EVIDENCE / "earlier-2026/results.ndjson"
SPY = "SPY-2026-09-18"
APPLE_PAY = "AAPL-2026-11-12-pay"
CLOSE_DATES = {
    "AAPL-2026-02-09": "2026-02-06",
    "AAPL-2026-05-11": "2026-05-08",
    "AAPL-2026-08-10": "2026-08-07",
    "AAPL-2026-11-12": "2026-11-11",
    "MSFT-2026-11-19": "2026-11-18",
    "COST-2026-11-24": "2026-11-23",
    "MSFT-2026-02-19": "2026-02-18",
    "MSFT-2026-05-21": "2026-05-20",
    "MSFT-2026-08-20": "2026-08-19",
    "COST-2026-10-30": "2026-10-29",
    "NVDA-2026-03-11": "2026-03-10",
    "NVDA-2026-06-04": "2026-06-03",
    "NVDA-2026-09-10": "2026-09-09",
    APPLE_PAY: "2026-11-16",
}
BP = Decimal(10000)
# Unrounded Nasdaq regular-session closes (USD) used for the prior-close denominator.
SOURCE_CLOSES = {
    "AAPL-2026-02-09": Decimal("278.12"),
    "AAPL-2026-05-11": Decimal("293.32"),
    "AAPL-2026-08-10": Decimal("313.33"),
    "AAPL-2026-11-12": Decimal("355.63"),
    "MSFT-2026-11-19": Decimal("508.29"),
    "COST-2026-11-24": Decimal("1097.91"),
}
EARLIER_2026_CLOSES = {
    "MSFT-2026-02-19": Decimal("399.60"),
    "MSFT-2026-05-21": Decimal("421.06"),
    "MSFT-2026-08-20": Decimal("484.31"),
    "COST-2026-10-30": Decimal("996.08"),
    "NVDA-2026-03-11": Decimal("184.77"),
    "NVDA-2026-06-04": Decimal("214.75"),
    "NVDA-2026-09-10": Decimal("223.67"),
}
XSTOCKS_RETAINED = Decimal("0.70")
XSTOCKS_GROSS_YIELD_ROUNDING_BPS = XSTOCKS_RETAINED * Decimal("0.000000005")
XSTOCKS_MATCH_TOLERANCE_BPS = Decimal("0.000000012")


def report_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def observed_dividends(*, include_earlier_2026=False):
    paths = (HISTORICAL, APPLE_HISTORY, CUTOFF, EARLIER_2026) if include_earlier_2026 else (HISTORICAL, APPLE_HISTORY, CUTOFF)
    return [
        row for path in paths for row in report_rows(path)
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
    retained = {"ondo": Decimal("0.70"), "coinbase": Decimal("0.65"), "robinhood": Decimal("0.70"),
                "xstocks": XSTOCKS_RETAINED}[product]

    cum_gross = yields[event]
    # D / (P - D) = (D / P) / (1 - D / P). No source price is redistributed.
    ex_gross = cum_gross / (1 - cum_gross / BP)
    cum_net = cum_gross * retained
    ex_net = ex_gross * retained
    observed = observed_bps(row)
    return {
        "gross": (cum_gross, ex_gross),
        "net": (cum_net, ex_net),
        "residual": (observed - cum_net, observed - ex_net),
    }


def fmt(value):
    rounded = value.quantize(Decimal("0.00001"))
    return f"{rounded + Decimal(0):.5f}".replace("-", "−")


def scenario_table(rows):
    yields = reference_yields(rows)
    lines = [
        "| Deployment | Gross cum / ex | Conditional net cum / ex | Residual vs cum-close / ex-adjusted scenario |",
        "| --- | ---: | ---: | ---: |",
    ]
    deployments = {"coinbase": "Coinbase", "ondo": "Ondo", "robinhood": "RHJ", "xstocks": "xStocks"}
    for row in sorted(rows, key=lambda row: row["ex_date_et"]):
        name = f'{row["ex_date_et"][5:]} {row["symbol"]} {deployments[row["product"]]}'
        values = scenario(row, yields)
        cells = ["—"] * 3 if values is None else [
            " / ".join(map(fmt, pair)) for pair in values.values()
        ]
        lines.append("| " + " | ".join([name, *cells]) + " |")
    return "\n".join(lines)


def xstocks_equity_dividends(rows):
    return [row for row in rows if row["product"] == "xstocks" and row["event"] != SPY]


def observed_bps(row):
    observation = row["selected_observation"]
    return audit.replay.bps(observation["before_wad"], observation["after_wad"])


def xstocks_table(rows):
    rows = xstocks_equity_dividends(rows)
    yields = reference_yields(rows)
    gross = {event["id"]: Decimal(event["gross_usd"]) for event in audit.load(audit.PUBLIC_CONFIG)["events"]
             if event["gross_usd"] is not None}
    lines = [
        "| Ex-date | Observed (bps) | Prior-close scenario (bps) | Source-close scenario, 8 dp (bps) |"
        " Residual vs prior close (bps) |"
        " Residual vs ex-adjusted (bps) | Price implied by 70% cash |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for row in rows:
        values = scenario(row, yields)
        prior, ex_adjusted = values["residual"]
        observed = observed_bps(row)
        implied_price = gross[row["event"]] * XSTOCKS_RETAINED * BP / observed
        residuals = f"{prior:+.9f} | {ex_adjusted:+.9f}".replace("-", "−")
        lines.append(
            f'| {row["ex_date_et"]} {row["symbol"]} | {observed:.8f} | {values["net"][0]:.9f} |'
            f' {source_close_scenario(row["event"]):.8f} |'
            f' {residuals} | ${implied_price:.2f} |'
        )
    return "\n".join(lines)


def source_close_scenario(key):
    """70% of gross yield from the unrounded source close, rounded half-up to 8 dp (bps)."""
    gross = Decimal(public_event(key)["gross_usd"])
    close = SOURCE_CLOSES[key] if key in SOURCE_CLOSES else EARLIER_2026_CLOSES[key]
    with localcontext() as ctx:
        ctx.prec = 45
        value = XSTOCKS_RETAINED * BP * gross / close
    return value.quantize(Decimal("1e-8"), rounding=ROUND_HALF_UP)


def public_event(key):
    event_key = key.removesuffix("-pay")
    return next(event for event in audit.load(audit.PUBLIC_CONFIG)["events"] if event["id"] == event_key)


def check_close(key, event, usd, yields):
    """Check a source-supplied close without persisting the provider data."""
    try:
        close = Decimal(usd)
    except InvalidOperation:
        raise ValueError(f"{key}: enter a decimal USD close") from None
    if not close.is_finite() or close <= 0:
        raise ValueError(f"{key}: USD close must be finite and positive")
    with localcontext() as ctx:
        ctx.prec = 45
        actual = Decimal(event["gross_usd"]) * BP / close
        if audit.fmt(actual) != audit.fmt(yields[key]):
            raise ValueError(f"{key}: close does not reproduce the published gross yield")
    return audit.fmt(actual)


def refetch_close(key, yields):
    event = public_event(key)
    if key == APPLE_PAY:
        end, basis = event["pay_date"], "pay_date"
    else:
        end, basis = (date.fromisoformat(event["ex_date"]) - timedelta(days=1)).isoformat(), "pre_ex"
    close = audit.capture_close(event, {"fetch_close": basis}, audit.instant(end, 18))
    if close.get("date_et") != CLOSE_DATES[key]:
        raise ValueError(f"{key}: expected exact Nasdaq close date {CLOSE_DATES[key]}. "
                         f"{close.get('error', 'Provider returned a different date')}")
    check_close(key, event, close["usd"], yields)
    return close["source"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--live-close", choices=CLOSE_DATES, help="refetch one exact Nasdaq close")
    mode.add_argument("--check-close", nargs=2, metavar=("KEY", "USD"),
                      help="check a cited close supplied by the reader")
    mode.add_argument("--xstocks", action="store_true", help="show the xStocks equity scenarios at full report precision")
    mode.add_argument("--expanded", action="store_true",
                      help="show the expanded 13-event 2026 xStocks equity scenarios (core 6 + 7 earlier 2026)")
    args = parser.parse_args()
    rows = observed_dividends(include_earlier_2026=bool(args.expanded or args.check_close or args.live_close))
    if args.check_close:
        key, usd = args.check_close
        if key not in CLOSE_DATES:
            parser.error(f"unknown close key {key}")
        try:
            gross = check_close(key, public_event(key), usd, reference_yields(rows))
        except ValueError as error:
            parser.exit(1, f"{error}\n")
        print(f"{key} ({CLOSE_DATES[key]}): matched gross yield {gross} bps")
    elif args.live_close:
        try:
            source = refetch_close(args.live_close, reference_yields(rows))
        except ValueError as error:
            parser.exit(1, f"{error}\n")
        print(f"Matched {args.live_close} gross yield from {source}")
    elif args.xstocks or args.expanded:
        print(xstocks_table(sorted(rows, key=lambda r: (r["ex_date_et"], r["symbol"])) if args.expanded else rows))
    else:
        print(scenario_table(rows))


if __name__ == "__main__":
    main()
