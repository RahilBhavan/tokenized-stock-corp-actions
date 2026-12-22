# Handoff

Round five scored **9/10** on `5a93b09` (history 6 → 8 → 8 → 9 → 9). The round-five repair commit closes its agent-owned gaps (source-close column and test, answer line, stale counts) and awaits a round-six independent review. [Scorecard](QUALITY.json) · [Independent findings](docs/QUALITY.md)

Two underlying stock splits produced seven deployment observations. The earlier Apple follow-up adds three Ondo BNB replayed transitions and one RHJ replayed transition with likely dividend attribution. The results give exact November clock bounds and identify the scope of the oracle pause flags. The source register credits the October 8 ledger's published 0.7× step and documents the additional archive evidence. [Results](docs/RESULTS.md) · [Ledger overlap](docs/SOURCES.md#prior-art)

Rahil approved GitHub publication and MIT licensing for code. He retains the decision on figure and card design, whether to post, and when to run the December capture. The capture is manual. [Public repository](https://github.com/RahilBhavan/tokenized-stock-corp-actions)

## Reproduction

Run the [public commands](README.md#run-it) in a clean export. The public verifier checks 71 rows (57 through the November cutoff, including seven from earlier in 2026, and 14 from the December interim capture), including 34 unique measured action-by-deployment observations across 17 events. Both scenario tables recompute from derived yields and exact onchain values. The reader-supplied close check reproduces the older Apple yields from [dated filings](docs/SOURCES.md#apple-close-corroboration). The optional Nasdaq refetch checks the exact dated source close. The optional RPC verifier checks the pinned calls, headers and receipt of a measured deployment. Public endpoints may decline a request.

The [earlier Apple capture command](docs/SOURCES.md#earlier-apple-source-checks) reruns the four new discoveries and replays the saved snapshot. The [original input commands](docs/SOURCES.md#fetch-and-replay) verify original captures against their hashes and reproduce the four predecessor exports. Source captures stay outside the public tree. Export the public ref if your clone retains local historical objects. The [MIT License](LICENSE) covers code, and the fonts carry [OFL notices](assets/fonts/README.md).

### Implementation verification

| Rubric dimension | Evidence |
| --- | --- |
| Answer | README and Results distinguish two underlying splits and seven deployments. The November evening range is tested at both endpoints. |
| Evidence | The four earlier Apple discoveries reproduced with keyless RPC, and all public fields agree with the captured rows. Receipts and adjacent state establish the steps. Attribution for these four uses timing, size and continuity. |
| Reproducibility | After the round-five repair, `python3 -m unittest discover -s tests -v` reports **33 tests with 9 original-capture skips** in a clean export of tracked files, and **39 tests with no skips** with authorized originals (two new tests: source-close equality, README answer line). At the December interim capture a clean checkout reports 39 tests with 9 skips. `python3 scripts/verify_results.py` checked 50 rows and `python3 scripts/replay.py` reproduced the five observability rows. The tracked PNGs re-rendered byte-for-byte. |
| Usefulness | The October 8 JSON file's three xStocks 0.7× rows, August Apple activation and rounded multipliers were checked directly. The later Solana AAPLon level corroborates the BNB post-August level. |
| Completeness | The earlier Apple capture and replay matched byte for byte. The clean December command with `--as-of 2026-11-01T00:00:00Z` yielded 14 pending rows and byte-identical replay. A second clean capture with `--as-of 2026-11-26T19:59:00Z --target COST-2026-11-24-rhj-rh --target MSFT-2026-11-19-ondo-bnb` matched both published cutoff rows on all public fields. |
| Documentation | `git diff --check` passed. The working documentation uses the independent scores only for the reviewed commits. The original scorecards and code license agree byte for byte with the public baseline. |
| Post kit | All four direct Results links returned HTTP 200 and their headings exist on public `main`. The exact rendered assets, word counts and inspection are recorded below. |
| Code | `python3 scripts/verify_results.py` checked 50 rows. `python3 scripts/dividend_scenarios.py` and `python3 scripts/dividend_scenarios.py --xstocks` reproduced both tables. `--xstocks` now prints a source-close scenario column (8 dp, half-up, from the unrounded closes). A test asserts it equals the observed step for the four matches and differs for February and November Apple. Tests also check the tolerance margin and reject changed scenario inputs. |

These additional public commands matched live state and price evidence.

```bash
(
  set -e
  for target in AAPL-2026-02-09-ondo-bnb AAPL-2026-05-11-ondo-bnb \
    AAPL-2026-08-10-ondo-bnb AAPL-2026-08-10-rhj-rh AAPL-2026-08-10-xstocks-eth \
    AAPL-2026-11-12-coinbase-base SOXX-2026-11-05-ondo-bnb SNDK-2026-11-20-ondo-bnb; do
    python3 scripts/verify_results.py --live "$target"
  done
  python3 scripts/dividend_scenarios.py --check-close AAPL-2026-02-09 278.12
  python3 scripts/dividend_scenarios.py --check-close AAPL-2026-05-11 293.32
  python3 scripts/dividend_scenarios.py --check-close AAPL-2026-08-10 313.33
  python3 scripts/dividend_scenarios.py --live-close COST-2026-11-24
)
```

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

All five PNGs matched the clean rerender byte for byte. The SVG tests inspect boundary captions, plotted positions, axes, contrast, data-derived alt text, product isolation and the 20-word cap. The cards contain 16, 16, 17 and 18 visible words in draft order. The exports use the Proofline 1.0.0 palette and were inspected at their native dimensions and at 342 px feed width.

Exact PNG SHA-256 digests

| File | SHA-256 |
| --- | --- |
| `docs/summary.png` | `379a62679b3c9160c5e999cf26ee2adb3e1af9fde0bc4268cdbf49a7a6835899` |
| `posts/cards/split-day.png` | `634c4f651ed56f38abb6dd6046ca07ae2707666abf4d78dca8026b49baff3be3` |
| `posts/cards/coinbase-apple.png` | `d3c026229c64203893e8ec4063b00a99e1600a9161904e52a81b4841adc57053` |
| `posts/cards/spyx-september.png` | `1dd0742f3dad0012fed3eaef8dd44f7161c3808fc0113884b2a1551c59c80152` |
| `posts/cards/xstocks-dividends.png` | `2b4a53ee5ace8f93fe064e2bf8a0fde115510eb5e0adce86cbc9f627c7b8952d` |

Rahil’s visual review and posting decisions remain pending.

## December manual rerun

The November 26, 2026 19:59 UTC cutoff leaves seven future rows and the MSFTc payment window open. COST and MSFT already have measured November deployments and can still have later searched windows. Check the December SPY amount in the [State Street workbook](https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx). The conditional December 31 SPY excise distribution remains outside the queue until confirmed.

| Event | Ex-date (ET) | Payment date (ET) | Follow-up at the November cutoff |
| --- | --- | --- | --- |
| COST special cash dividend | 2026-11-24 | 2026-12-04 | Three measured November rows, search applicable pay windows |
| MSFT quarterly cash dividend | 2026-11-19 | 2026-12-10 | Three measured November rows, MSFTc payment window open |
| NVDA quarterly cash dividend | 2026-12-02 | 2026-12-23 | Four pending deployments |
| SPY quarterly distribution | 2026-12-18 | 2027-01-29 | Three pending deployments and amount pending |

A December 22 interim capture is saved in [the results](docs/RESULTS.md#december-interim-capture). Next milestones are the NVDA payment window after December 26 at 00:00 ET, then the full queue.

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
