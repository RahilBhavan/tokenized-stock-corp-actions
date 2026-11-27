# Handoff

Final independent score: **8/10** for [reviewed commit c114924](https://github.com/RahilBhavan/tokenized-stock-corp-actions/commit/c1149241b61626f003f964bd2e5d6a1b417d1fe5). The three rounds scored **6 → 8 → 8**. The loop stopped at the plateau and the three-round limit. Documentation and the post kit set the final score. [Scorecard](QUALITY.json) · [Independent findings](docs/QUALITY.md)

Two underlying stock splits produced seven deployment observations. The first card can imply seven underlying splits. The scorecard also lists gaps in prior-art credit, historical Apple deployment coverage, timing precision, and tests of the matching tolerance. Review those findings before using the drafts.

Rahil approved GitHub publication and MIT licensing for code. He retains the decision on figure and card design, whether to post, and when to run the December capture. The capture is manual. [Public repository](https://github.com/RahilBhavan/tokenized-stock-corp-actions)

## Reproduction

Run the [public commands](README.md#run-it) in a clean export. The public verifier checks 46 rows, including 22 unique measured rows. The scenario tables recompute from published gross yields and exact onchain values. The reader-supplied close check independently reproduces the older Apple yields from [dated filings](docs/SOURCES.md#apple-close-corroboration). The optional Nasdaq refetch checks the exact dated source close and the optional RPC verifier checks a single measured deployment. Public endpoints may decline a request.

The [source register](docs/SOURCES.md#fetch-and-replay) gives checksum-verified replay commands for authorized original captures. Those inputs are excluded from the public tree because source availability and redistribution rights vary. The sanitized publication root carries original analysis, reduced evidence, pins and hashes. Export only the public ref when working in a clone that still retains prior local objects. The [MIT License](LICENSE) covers project code and the fonts carry [OFL notices](assets/fonts/README.md).

### Round-two implementation verification

- Ran `python3 -m unittest discover -s tests -v` on Python 3.14.8. The clean export reported 26 tests and nine original-capture skip entries, including skipped subtests and a test class. With authorized originals all 32 tests passed. `python3 scripts/verify_results.py` checked 46 public rows, and `python3 scripts/dividend_scenarios.py` and `python3 scripts/dividend_scenarios.py --xstocks` reproduced both Results tables.
- Ran `python3 scripts/verify_results.py --live TARGET` for `AAPL-2026-02-09-xstocks-eth`, `AAPL-2026-05-11-xstocks-eth`, `AAPL-2026-08-10-xstocks-eth`, `AAPL-2026-11-12-xstocks-eth`, `MSFT-2026-11-19-xstocks-eth` and `COST-2026-11-24-xstocks-eth`. All six matched the pinned historical calls and headers.
- Also matched the pinned live evidence for `SOXX-2026-11-05-ondo-bnb`, `SNDK-2026-11-20-ondo-bnb`, `SPY-2026-09-18-xstocks-eth` and `AAPL-2026-11-12-coinbase-base`. The Ondo checks cover the four sampled boundary blocks per asset.
- Used `python3 scripts/dividend_scenarios.py --check-close KEY USD` with the three cited EDGAR inputs. The gross yields match at eight decimal places. Independent fraction arithmetic on all six before/after multipliers and the unrounded close inputs confirmed the 4-of-6 result. The February pay-date close widens the February residual under the 30% assumption.
- Ran `python3 scripts/dividend_scenarios.py --live-close KEY` for all seven keys. Both November Apple inputs and the Microsoft and Costco prior closes matched. The three older Apple requests returned no usable close and exited 1. EDGAR corroborates the closes without establishing the original Nasdaq response bytes. Replay with authorized originals covers those bytes as saved.
- The [original-input commands](docs/SOURCES.md#fetch-and-replay) validated all 30 capture files, reproduced five observability rows and matched all four audit exports byte for byte. The December capture and replay command below also matched byte for byte with `--as-of 2026-11-01T00:00:00Z` added to capture, producing 14 pending rows in a clean export.

## Visuals

The report figure is `docs/summary.png`. The four exact PNGs, standalone copy, alt text and report links are in the [draft kit](posts/DRAFTS.md). The renderer uses the bundled fonts through an isolated Fontconfig file. The tracked PNGs were generated with librsvg 2.63.3, Cairo 1.18.6, Pango 1.58.2, HarfBuzz 14.6.0 and Fontconfig 2.18.3 on x86-64 Linux. Other renderer builds can rasterize glyphs differently. The SVG source can be regenerated with Python alone.

```bash
(
  set -e
  python3 scripts/render_summary.py --output data/visual-check/summary.png --cards-dir data/visual-check/cards
  cmp docs/summary.png data/visual-check/summary.png
  for card in posts/cards/*.png; do
    cmp "$card" "data/visual-check/cards/${card##*/}"
  done
)
```

All five PNGs matched the clean rerender byte for byte. The SVG tests inspect boundary captions, plotted positions, axes, contrast, data-derived alt text, product isolation and the 20-word cap. The cards contain 15–17 visible words and each draft link resolves to its specific Results heading. The exports use the Proofline 1.0.0 palette and were inspected at their native dimensions and at 342 px feed width.

Exact PNG SHA-256 digests

| File | SHA-256 |
| --- | --- |
| `docs/summary.png` | `6b660b790f182a36a2ca03dc6887ee323f04af24ef2a5b99923a7f55ea01cfc2` |
| `posts/cards/split-day.png` | `2317e1b30b870fe0ca39249ece4c93520f80a4b451aca4cdf2f3b638de67c81e` |
| `posts/cards/coinbase-apple.png` | `d3c026229c64203893e8ec4063b00a99e1600a9161904e52a81b4841adc57053` |
| `posts/cards/spyx-september.png` | `1dd0742f3dad0012fed3eaef8dd44f7161c3808fc0113884b2a1551c59c80152` |
| `posts/cards/xstocks-dividends.png` | `d5ea282b29eb38a967c5788badb430e55b8aab9cc7bfa20fb70096c5f6e3d0c4` |

Rahil’s visual review and posting decisions remain pending.

## December manual rerun

The November 26, 2026 19:59 UTC cutoff leaves seven future rows and the MSFTc payment window open. COST and MSFT already have measured November deployments and can still have later searched windows. Check the December SPY amount in the [State Street workbook](https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx). The conditional December 31 SPY excise distribution remains outside the queue until confirmed.

| Event | Ex-date (ET) | Payment date (ET) | Follow-up at the November cutoff |
| --- | --- | --- | --- |
| COST special cash dividend | 2026-11-24 | 2026-12-04 | Three measured November rows, search applicable pay windows |
| MSFT quarterly cash dividend | 2026-11-19 | 2026-12-10 | Three measured November rows, MSFTc payment window open |
| NVDA quarterly cash dividend | 2026-12-02 | 2026-12-23 | Four pending deployments |
| SPY quarterly distribution | 2026-12-18 | 2027-01-29 | Three pending deployments and amount pending |

Run the full queue after February 1, 2027 at 00:00 ET plus the 32-block confirmation buffer. Use a clean checkout for the public capture plan. The command creates a fresh output directory for each run. For an interim check after a milestone, add repeatable `--target` flags to the capture command. [Published target keys](evidence/slice2/december-queue.ndjson)

```bash
(
  set -euo pipefail
  mkdir -p data
  run_dir="$(mktemp -d data/december-XXXXXXXX)"
  capture_status=0
  replay_status=0
  python3 scripts/audit.py capture --group december \
    --snapshot "$run_dir/snapshot.json" > "$run_dir/results.ndjson" || capture_status=$?
  test -s "$run_dir/snapshot.json"
  python3 scripts/audit.py replay --snapshot "$run_dir/snapshot.json" > "$run_dir/replay.ndjson" ||
    replay_status=$?
  cmp "$run_dir/results.ndjson" "$run_dir/replay.ndjson"
  test "$capture_status" -eq "$replay_status"
  printf 'Saved %s\n' "$run_dir"
  exit "$capture_status"
)
```

Inspect the saved rows for unresolved reads, open windows and the SPY amount. Capture and replay return status 1 on unresolved rows. After the milestones, update the results and dated visuals from the new evidence. The run is manual.
