#!/usr/bin/env python3
"""Render the pinned split timing and Apple dividend comparators to a PNG."""

import argparse
from decimal import Decimal
from html import escape
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
ROWS = ROOT / "evidence/slice2/historical-results.ndjson"
DEPLOYMENTS = {
    ("xstocks", 1): "xStocks · Ethereum",
    ("coinbase", 8453): "Coinbase · Base",
    ("robinhood", 4663): "RHJ · Robinhood Chain",
    ("ondo", 56): "Ondo · BNB Chain",
}


def label(x, y, content, size=32, *, anchor="start", style=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}"'
            f' class="{style}">{escape(content)}</text>')


def line(x1, y1, x2, y2, style="axis"):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{style}"/>'


def mark(x, y, style):
    return f'<circle cx="{x}" cy="{y}" r="12" class="{style}"/>'


def signed(value, places):
    return f"{value:+.{places}f}".replace("-", "−")


def duration(seconds):
    if seconds == 0:
        return "At open"
    sign = "−" if seconds < 0 else "+"
    minutes, seconds = divmod(abs(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    units = ((hours, "h"), (minutes, "m"), (seconds, "s"))
    return sign + " ".join(f"{value}{unit}" for value, unit in units if value)


def split_panel(rows):
    ordered = sorted(rows, key=lambda row: (row["ex_date_et"], row["timing"]["seconds_from_ex_regular_open"]))
    x0, x1 = 500, 905
    axis_y = 773

    def position(seconds):
        return x0 + (x1 - x0) * (seconds / 3600 + 10) / 14

    at_open = position(0)
    parts = [label(64, 282, "Change time relative to the 09:30 ET regular-session open", 37),
             line(at_open, 320, at_open, axis_y, "reference")]
    for index, row in enumerate(ordered):
        y = 362 + 62 * index
        seconds = row["timing"]["seconds_from_ex_regular_open"]
        deployment = DEPLOYMENTS[row["product"], row["chain_id"]]
        exact_mark = "" if row["exact_split_ratio"] else "*"
        style = "observed" if seconds > 0 else "scenario"
        parts.extend([label(64, y, f'{row["symbol"]} · {deployment}{exact_mark}', 34),
                      mark(position(seconds), y - 10, style),
                      label(1136, y, duration(seconds), 34, anchor="end")])

    parts.append(line(x0, axis_y, x1, axis_y))
    for hour, caption in ((-10, "−10h"), (-5, "−5h"), (0, "0h"), (4, "+4h")):
        x = position(hour * 3600)
        parts.extend([line(x, axis_y, x, axis_y + 12),
                      label(x, axis_y + 47, caption, 34, anchor="middle")])
    parts.extend([label(64, 879, "The Ondo oracle flagged both assets paused before applying the splits.", 34),
                  label(64, 924, "*SOXXon was 125 wei short of exactly 3×.", 34)])
    return parts


def dividend_panel(rows):
    ordered = sorted(rows, key=lambda row: Decimal(row["error_bps"]))
    left, right = 550, 950
    bound = Decimal("0.04")

    def position(bps):
        return float(left + (bps + bound) * (right - left) / (2 * bound))

    zero = position(Decimal(0))
    axis_y = 1235
    parts = [label(64, 1030, "November Apple dividend", 47, style="heading"),
             label(64, 1073, "Changes were about 5 bps. Dots show the gap to each net scenario.", 34),
             line(zero, 1100, zero, axis_y, "reference")]
    for index, row in enumerate(ordered):
        y = 1148 + 56 * index
        error = Decimal(row["error_bps"])
        parts.extend([label(64, y, DEPLOYMENTS[row["product"], row["chain_id"]], 34),
                      mark(position(error), y - 10, "scenario"),
                      label(1136, y, signed(error, 5), 34, anchor="end")])

    parts.append(line(left, axis_y, right, axis_y))
    for bps, caption in (("-0.04", "−0.04"), ("0", "0"), ("0.04", "+0.04")):
        x = position(Decimal(bps))
        parts.extend([line(x, axis_y, x, axis_y + 12),
                      label(x, axis_y + 47, caption, 34, anchor="middle")])
    parts.extend([label(64, 1340, "Gap (bps) depends on the closing price and stated deductions.", 34),
                  label(64, 1385, "Actual reinvestment prices and deductions are unknown.", 34)])
    return parts


def figure(rows):
    splits = [row for row in rows if row["kind"] == "split"]
    dividends = [row for row in rows if row["kind"] == "dividend" and row["error_bps"] is not None]
    exact = sum(row["exact_split_ratio"] is True for row in splits)
    if not splits or not dividends or any(row["symbol"] != "AAPL" for row in dividends):
        raise ValueError("The pinned split and Apple comparator rows are required")
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1530" viewBox="0 0 1200 1530"'
        ' role="img" aria-labelledby="chart-title">',
        '<title id="chart-title">Split activation times and Apple dividend scenario differences</title>',
        '<style>'
        'text {fill:#142E28;font-family:"IBM Plex Sans";font-variant-numeric:tabular-nums}'
        '.heading {font-family:Archivo;font-weight:900}'
        '.paper {fill:#F4F5EF}'
        '.axis,.reference {stroke:#142E28;stroke-width:1.5}'
        '.reference {stroke-dasharray:6 6}'
        '.observed {fill:#DFFF5E;stroke:#142E28;stroke-width:3}'
        '.scenario {fill:#F4F5EF;stroke:#142E28;stroke-width:3}'
        '</style>',
        '<rect width="1200" height="1530" class="paper"/>',
        label(64, 100, "Tokenized stocks", 39),
        label(64, 178, f"{exact} of {len(splits)} split ratios matched exactly", 60, style="heading"),
        *split_panel(splits),
        line(64, 965, 1136, 965),
        *dividend_panel(dividends),
        line(64, 1428, 1136, 1428),
        label(64, 1481, "Issuer notices · Nasdaq closes · Public RPC · Nov 26, 2026", 35),
        "</svg>",
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--font-dir", type=Path, help="directory containing Archivo and IBM Plex Sans font files")
    parser.add_argument("--svg", action="store_true", help="write the vector input for inspection")
    args = parser.parse_args()
    chart = figure([json.loads(line) for line in ROWS.read_text().splitlines()])
    if args.svg:
        if not args.output:
            parser.error("--svg requires --output")
        args.output.write_text(chart + "\n")
        return

    required = ("Archivo-VF.ttf", "IBMPlexSans-Regular.ttf")
    if args.font_dir is not None and not all((args.font_dir / font).is_file() for font in required):
        parser.error("--font-dir must contain " + " and ".join(required))
    output = args.output or ROOT / "data/summary.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    if args.font_dir is None:
        subprocess.run(["rsvg-convert", "--output", str(output)], input=chart.encode(), check=True)
        return
    with TemporaryDirectory(prefix="audit-chart-", dir=output.parent) as directory:
        fontconfig = Path(directory) / "fonts.conf"
        fontconfig.write_text(
            '<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
            f'<fontconfig><dir>{escape(str(args.font_dir.resolve()))}</dir>'
            f'<cachedir>{escape(directory)}</cachedir></fontconfig>'
        )
        subprocess.run(["rsvg-convert", "--output", str(output)], input=chart.encode(),
                       env={**os.environ, "FONTCONFIG_FILE": str(fontconfig)}, check=True)


if __name__ == "__main__":
    main()
