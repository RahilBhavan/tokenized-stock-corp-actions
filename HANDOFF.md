# Handoff

The round-one repair starts from public main `131dc07` in the [sanitized repository](https://github.com/RahilBhavan/tokenized-stock-corp-actions). Astra owns verification, commit and fast-forward. Opus’s [round-one report](docs/QUALITY.md) and [scorecard](QUALITY.json) record a historical 6/10. Sonnet’s earlier FAIL and the first repair are summarized in [Decisions](docs/DECISIONS.md).

## Reproduction

Run the [public commands](README.md#run-it) in a clean export. The public verifier checks 46 rows, including 22 unique measured rows. The scenario table recomputes from published gross yields and exact onchain values. The optional Nasdaq refetch checks the exact dated source close and the optional RPC verifier checks a single measured deployment. Public endpoints may decline a request.

The [source register](docs/SOURCES.md#fetch-and-replay) gives checksum-verified replay commands for authorized original captures. Those inputs are excluded from the public tree because source availability and redistribution rights vary. The sanitized publication root carries original analysis, reduced evidence, pins and hashes. Export only the public ref when working in a clone that still retains prior local objects. The [MIT License](LICENSE) covers project code and the fonts carry [OFL notices](assets/fonts/README.md).

### Repair checks

- `python3 -m unittest discover -s tests -v` reported 22 tests and nine skip entries in the clean export, including skipped subtests and the original-cache test class. All 28 tests passed with authorized originals.
- `python3 scripts/verify_results.py` checked all 46 public rows. With `--live`, the pinned Coinbase AAPL, Ondo SOXXon, RHJ COST and SPYx reads matched. The first SPYx attempt returned an HTTP error and the retry matched.
- `python3 scripts/dividend_scenarios.py --live-close KEY` matched both November AAPL closes and the MSFT and COST prior closes. The February, May and August Apple refetches returned no usable close. Their original checks remain available with authorized captures.
- The 30 original-file hashes matched. The slice 1 replay produced five rows and the four exact audit replays in [Sources](docs/SOURCES.md#fetch-and-replay) matched byte for byte. The public Ondo token registry fetched by commit matched its recorded digest.
- A cache-free full-queue smoke run with `--as-of 2026-11-01T00:00:00Z` produced 14 pending rows and exact capture-to-replay agreement. The dated follow-up below remains pending.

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

The clean export reproduced all five PNGs byte for byte. The SVG tests inspect captions, plotted positions, axes, contrast and the word cap. The four rendered cards contain 14–16 visible words under the test’s count.

Rahil’s review of the updated figure and exact cards is pending. Draft status confers no posting authority.

## December manual rerun

The November 26, 2026 19:59 UTC cutoff leaves seven future rows and the MSFTc payment window open. COST and MSFT already have measured November deployments and can still have later searched windows. Check the December SPY amount in the [State Street workbook](https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx). The conditional December 31 SPY excise distribution remains outside the queue until confirmed.

| Event | Ex-date (ET) | Payment date (ET) | Follow-up at the November cutoff |
| --- | --- | --- | --- |
| COST special cash dividend | 2026-11-24 | 2026-12-04 | Three measured November rows, search applicable pay windows |
| MSFT quarterly cash dividend | 2026-11-19 | 2026-12-10 | Three measured November rows, MSFTc payment window open |
| NVDA quarterly cash dividend | 2026-12-02 | 2026-12-23 | Four pending deployments |
| SPY quarterly distribution | 2026-12-18 | 2027-01-29 | Three pending deployments and amount pending |

Run the full queue after February 1, 2027 at 00:00 ET plus the 32-block confirmation buffer. For an interim check, add repeatable `--target` flags using the [published keys](evidence/slice2/december-queue.ndjson). Run in a fresh local output directory so each run preserves its evidence.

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
