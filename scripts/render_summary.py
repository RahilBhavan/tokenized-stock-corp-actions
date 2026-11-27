#!/usr/bin/env python3
"""Render the cutoff report figure and draft social cards from published results."""

import argparse
from datetime import date, datetime
from decimal import Decimal
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape

from dividend_scenarios import (
    HISTORICAL, XSTOCKS_MATCH_TOLERANCE_BPS, XSTOCKS_RETAINED,
    observed_dividends, reference_yields, report_rows, scenario, xstocks_equity_dividends,
)
from audit import ROOT

FONTS = ROOT / "assets/fonts"
INK, PAPER, CITRUS = "#142E28", "#F4F5EF", "#DFFF5E"
DEPLOYMENTS = {
    ("coinbase", 8453): "Coinbase Base",
    ("ondo", 56): "Ondo BNB",
    ("robinhood", 4663): "Robinhood Chain",
    ("xstocks", 1): "xStocks Ethereum",
}


def label(x, y, content, size, *, anchor="start", heading=False):
    font = 'font-family="Archivo" font-weight="900"' if heading else 'font-family="IBM Plex Sans"'
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"'
            f' fill="{INK}" {font}>{escape(content)}</text>')


def line(x1, y1, x2, y2, *, reference=False):
    dash = ' stroke-dasharray="6 6"' if reference else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1.5"{dash}/>'


def mark(x, y, emphasis):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{CITRUS if emphasis else PAPER}" stroke="{INK}" stroke-width="3"/>'


def axis_position(value, low, high, left, right, name):
    if (isinstance(value, Decimal) and not value.is_finite()) or not low <= value <= high:
        raise ValueError(f"{name} value {value} outside [{low}, {high}]")
    return left + (right - left) * float((value - low) / (high - low))


def duration(seconds):
    minutes, seconds = divmod(abs(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    units = ((hours, "h"), (minutes, "m"), (seconds, "s"))
    return " ".join(f"{value}{unit}" for value, unit in units if value)


def pause_duration(row):
    observation = row["selected_observation"]
    if observation.get("before_paused") is True and observation.get("after_paused") is False:
        start = datetime.fromisoformat(observation["pause_start_time"])
        end = datetime.fromisoformat(observation["effective_block_time"])
        seconds = int((end - start).total_seconds())
        if seconds <= 0:
            raise ValueError("Oracle pause boundaries are out of order")
        return seconds
    return None


def split_panel(rows):
    ordered = sorted(rows, key=lambda row: (row["ex_date_et"], row["timing"]["seconds_from_ex_regular_open"]))
    x0, x1, axis_y = 510, 935, 756

    def position(seconds):
        return axis_position(seconds, -36000, 14400, x0, x1, "Split timing")

    at_open = position(0)
    parts = [label(64, 275, "First changed block relative to the 09:30 ET regular open", 36),
             line(at_open, 300, at_open, axis_y, reference=True)]
    residuals = []
    pauses = []
    for index, row in enumerate(ordered):
        y = 351 + 60 * index
        seconds = row["timing"]["seconds_from_ex_regular_open"]
        deployment = DEPLOYMENTS[row["product"], row["chain_id"]]
        residual = row["split_cross_product_residual"]
        if residual:
            new, old = row["ratio_new_to_old"]
            sign = "below" if residual < 0 else "above"
            residuals.append(f'*{row["symbol"]} {deployment}: {Decimal(abs(residual)) / old:g} wei {sign} {new}:{old}.')
        pause = pause_duration(row)
        if pause is not None and 0 <= seconds < pause:
            pauses.append(f'{row["symbol"]} {duration(pause)}')
        sign = "−" if seconds < 0 else "+"
        parts.extend([label(64, y, f'{row["symbol"]} · {deployment}{"*" if residual else ""}', 34),
                      mark(position(seconds), y - 10, seconds > 0),
                      label(1136, y, sign + duration(seconds) if seconds else "At open", 34, anchor="end")])

    parts.append(line(x0, axis_y, x1, axis_y))
    for hour, caption in ((-10, "−10h"), (-5, "−5h"), (0, "0h"), (4, "+4h")):
        x = position(hour * 3600)
        parts.extend([line(x, axis_y, x, axis_y + 12), label(x, axis_y + 45, caption, 34, anchor="middle")])
    if pauses:
        parts.extend([label(64, 850, "Ondo BNB oracle pause flag, sampled boundaries", 32),
                      label(64, 891, " · ".join(pauses), 32)])
    if len(residuals) > 1:
        raise ValueError("Chart caption has space for one split residual")
    for residual in residuals:
        parts.append(label(64, 932, residual, 32))
    return parts


def cost_panel(dividends):
    row = next(row for row in dividends if row["target"] == "COST-2026-11-24-ondo-bnb")
    cum, ex = scenario(row, reference_yields(dividends))["net"]
    observed = Decimal(row["observed_bps"])
    left, right, axis_y = 510, 935, 1286

    def position(value):
        return axis_position(value, Decimal(190), Decimal(198), left, right, "Costco scenario")

    parts = [label(64, 1010, "Costco cash dividend on Ondo BNB", 46, heading=True),
             label(64, 1054, "Observed change and two 30%-withheld scenarios (bps)", 34)]
    for name, value, y in (("Prior close", cum, 1116), ("Observed", observed, 1173), ("Ex-adjusted reference", ex, 1230)):
        parts.extend([label(64, y, name, 34), mark(position(value), y - 10, name == "Observed"),
                      label(1136, y, f"{value:.2f}", 34, anchor="end")])
    parts.append(line(left, axis_y, right, axis_y))
    for tick in (190, 194, 198):
        x = position(Decimal(tick))
        parts.extend([line(x, axis_y, x, axis_y + 12), label(x, axis_y + 43, str(tick), 34, anchor="middle")])
    parts.extend([label(64, 1381, "Ex-adjusted subtracts gross cash from the prior close.", 32),
                  label(64, 1421, "The actual reinvestment price and deductions are unknown.", 32)])
    return parts


def svg(height, title, description, content):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}"'
        ' role="img" aria-labelledby="title description">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="description">{escape(description)}</desc>',
        f'<rect width="1200" height="{height}" fill="{PAPER}"/>',
        *content,
        "</svg>",
    ]) + "\n"


def split_headline(rows):
    if len(rows) != 7 or any(row["timing"]["ex_calendar_day_delta_et"] != 0 for row in rows):
        raise ValueError("Figure and split card require the seven ex-date split observations")
    return f"{len({row['event'] for row in rows})} stock splits", f"{len(rows)} deployments"


def figure(rows, dividends):
    events, deployments = split_headline(rows)
    title = f"{events} across {deployments}"
    return svg(1560, title, "All deployments adjusted on their ex-dates. The Costco panel compares two price scenarios.", [
        label(64, 104, "All deployments adjusted on their ex-dates", 39),
        label(64, 183, title, 54, heading=True),
        *split_panel(rows),
        line(64, 957, 1136, 957),
        *cost_panel(dividends),
        line(64, 1463, 1136, 1463),
        label(64, 1517, "Issuer notices · Nasdaq closes · Public RPC · Nov 26, 2026", 34),
    ])


def card(kicker, headline, detail, description):
    return svg(675, " ".join(headline), description, [
        label(64, 104, kicker, 43),
        '<rect x="64" y="158" width="112" height="12" fill="#DFFF5E"/>',
        *[label(64, 322 + 117 * index, text, 108, heading=True) for index, text in enumerate(headline)],
        label(64, 572, detail, 48),
    ])


def calendar_offset(days):
    count = abs(days)
    return f"{count} {'day' if count == 1 else 'days'} {'after' if days >= 0 else 'before'}"


def effective_date(timing):
    day = datetime.fromisoformat(timing["effective_et"]).date()
    return f"{day:%B} {day.day}"


def cards(splits, dividends):
    split_title = split_headline(splits)
    by_key = {row["target"]: row for row in dividends}
    coinbase = by_key["AAPL-2026-11-12-coinbase-base"]["timing"]
    spyx_row = by_key["SPY-2026-09-18-xstocks-eth"]
    spyx = spyx_row["timing"]
    spy_month = date.fromisoformat(spyx_row["ex_date_et"]).strftime("%B %Y")
    if coinbase["pay_calendar_day_delta_et"] != 0:
        raise ValueError("Coinbase Apple card requires a pay-date update")
    coinbase_ex = calendar_offset(coinbase["ex_calendar_day_delta_et"])
    spy_ex = calendar_offset(spyx["ex_calendar_day_delta_et"])
    spy_pay = calendar_offset(spyx["pay_calendar_day_delta_et"])
    equities = xstocks_equity_dividends(dividends)
    if not equities:
        raise ValueError("xStocks card requires equity dividend observations")
    yields = reference_yields(equities)
    matches = sum(abs(scenario(row, yields)["residual"][0]) <= XSTOCKS_MATCH_TOLERANCE_BPS for row in equities)
    retained = f"{XSTOCKS_RETAINED:.0%}"
    return {
        "split-day": card("Tokenized stocks · Nov 2026", split_title,
                          f"All {len(splits)} adjusted on the ex-date",
                          f"{split_title[0].capitalize()} across {split_title[1]}. "
                          "Every deployment adjusted on its stock-market ex-date."),
        "coinbase-apple": card("Coinbase’s Apple token · Nov 2026", ("Dividend update", "on pay day"),
                               f"{coinbase_ex} Apple’s ex-date",
                               f"Coinbase’s Apple token updated on the {effective_date(coinbase)} pay date, "
                               f"{coinbase_ex} the ex-date."),
        "spyx-september": card(f"SPYx · {spy_month} distribution", (spy_ex, "SPY’s ex-date"),
                               f"{spy_pay} SPY paid · likely update",
                               f"The likely SPYx update arrived on {effective_date(spyx)}, "
                               f"{spy_ex} SPY’s ex-date and {spy_pay} SPY paid."),
        "xstocks-dividends": card("xStocks equity dividend updates",
                                  (f"{matches} of {len(equities)} matched", f"{retained} of yield"),
                                  "Gross yield based on the prior close",
                                  f"{matches} of {len(equities)} sampled xStocks equity dividend updates came within "
                                  f"{XSTOCKS_MATCH_TOLERANCE_BPS:f} basis points of {retained} of gross yield "
                                  "using the prior close. Actual withholding is unknown."),
    }


def png(chart, output):
    with TemporaryDirectory(prefix="audit-chart-", dir=output.parent) as directory:
        fontconfig = Path(directory) / "fonts.conf"
        fontconfig.write_text(
            '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
            f'<fontconfig><dir>{escape(str(FONTS))}</dir><cachedir>{escape(directory)}</cachedir></fontconfig>',
            encoding="utf-8",
        )
        subprocess.run(["rsvg-convert", "--output", str(output)], input=chart.encode(), check=True,
                       env={**os.environ, "FONTCONFIG_FILE": str(fontconfig), "LC_ALL": "C"})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--cards-dir", type=Path, help="also render the four social cards to this directory")
    parser.add_argument("--svg", action="store_true", help="write SVG instead of PNG")
    args = parser.parse_args()
    if args.svg and args.output is None:
        parser.error("--svg requires --output")
    splits = [row for row in report_rows(HISTORICAL) if row["kind"] == "split"]
    dividends = observed_dividends()
    charts = [(args.output or ROOT / "data/summary.png", figure(splits, dividends))]
    if args.cards_dir is not None:
        ext = "svg" if args.svg else "png"
        charts.extend((args.cards_dir / f"{name}.{ext}", image) for name, image in cards(splits, dividends).items())
    for output, chart in charts:
        output.parent.mkdir(parents=True, exist_ok=True)
        if args.svg:
            output.write_text(chart, encoding="utf-8")
        else:
            png(chart, output)


if __name__ == "__main__":
    main()
