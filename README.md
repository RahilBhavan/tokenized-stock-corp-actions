# Tokenized stock corporate actions: Seven sampled splits applied on their ex-dates

![All seven sampled split adjustments occurred on the ex-date in New York. Two Ondo BNB adjustments came after the regular-session open. The lower panel compares two Apple dividend changes with stated-rate scenarios.](docs/summary.png)

This audit compares 2026 stock dividends and splits with historical multiplier and oracle state on xStocks, Ondo Global Markets, Coinbase B20 and Robinhood Jersey Stock Tokens. It measures when each deployment changed, how closely the split ratios matched and how sensitive the dividend comparisons are to the reference price.

## Results

- All seven sampled split deployments changed on their New York ex-dates in November 2026. Six matched the declared ratio exactly. Ondo SOXXon finished 125 wei below exactly 3×. Both Ondo BNB splits applied after the 09:30 ET regular-session open with their oracles flagged paused before application. [Historical result rows](evidence/slice2/historical-results.ndjson) · [Split timing and block pins](docs/RESULTS.md#splits)
- For Apple’s November 12, 2026 ex-date, the xStocks, Ondo BNB and Robinhood samples changed the evening before. Coinbase B20 changed on the November 16 pay date. The two Apple stated-rate comparisons are sensitive to the close used. [Dividend timings](docs/RESULTS.md#dividends) · [Close sensitivity](docs/RESULTS.md#november-apple-close-sensitivity)
- The November 26, 2026 19:59 UTC cutoff covered 16 historical deployment observations across seven underlying events. The follow-up queue had six measured November rows, one open MSFTc row and seven pending rows. [Historical rows](evidence/slice2/historical-results.ndjson) · [Cutoff rows](evidence/repair/december-cutoff.ndjson)

## How it works

`scripts/audit.py` matches dated announcements to public contract logs and adjacent block state. `scripts/replay.py` checks receipts, block ancestry and multiplier arithmetic. `scripts/verify_results.py` checks the published calculations and can re-read a single measured row from the pinned requests.

## Run it

Use Python 3.11+ with IANA timezone data. The clean checks use the standard library and require no credentials or package install. Without the cache, the suite reports 17 tests and 9 skips, including skipped subtests and one cache-dependent class. With original captures, all 23 tests pass.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/verify_results.py
mkdir -p data
python3 scripts/render_summary.py --svg --output data/summary.svg
```

The offline verifier checks the published multiplier changes, split exactness and timing. Refetch historical chain evidence for one row with the command below. The provider needs to serve the pinned historical blocks. The command saves fresh matched evidence under ignored `data/fresh/`.

```bash
python3 scripts/verify_results.py --live AAPL-2026-11-12-coinbase-base
```

Exact historical replay including comparator prices and source checks requires authorized access to [original captures](docs/SOURCES.md#fetch-and-replay). For PNG rendering, install `rsvg-convert` and provide a directory containing `Archivo-VF.ttf` and `IBMPlexSans-Regular.ttf` with `--font-dir`, or use system fonts. Only matching fonts and renderer versions can reproduce the original PNG bytes.

### December manual rerun

The queue follows COST, MSFT, NVDA and SPY through the relevant ex-date and payment windows. The last scheduled scan ends February 1, 2027 at 00:00 ET, followed by a 32-block confirmation buffer. Fresh captures may be partial. The SPY amount depends on the sponsor workbook. [Deployment queue](evidence/slice2/december-queue.ndjson) · [Window rules](docs/METHOD.md#capture-and-attribution)

```bash
(
  set -euo pipefail
  mkdir -p data
  run_dir="$(mktemp -d data/december-XXXXXXXX)"
  capture_status=0
  replay_status=0
  python3 scripts/audit.py capture --group december --target SPY-2026-12-18-xstocks-eth \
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

Run after the relevant window. Add repeatable `--target` flags for a bounded batch. Omitting the filter scans the full queue and may take longer. Capture and replay return status 1 if a row is unresolved. Check both exit statuses and inspect the saved results even when they match.

## Repository layout

- `docs/` contains the report, methods, sources, chart and reviews.
- `evidence/` contains published results, a capture plan, request pins and original-file hashes.
- `scripts/` contains the capture, replay, verification and rendering tools.
- `tests/` contains local behavior checks and original-capture replay tests.
- `posts/` contains text drafts based on the report.

## Documentation

[Public repository](https://github.com/RahilBhavan/tokenized-stock-corp-actions)

- [Results](docs/RESULTS.md) gives measurements, scenario comparisons and uncertainty.
- [Method](docs/METHOD.md) lists contract surfaces and measurement rules.
- [Sources](docs/SOURCES.md) records provenance, capture hashes and access.
- [Decisions](docs/DECISIONS.md) records design choices and the independent review history.
- [Quality review](docs/QUALITY.md) preserves the historical score and open findings.

## Sources

Issuer releases, filed offering terms, exchange notices, reference prices and public chain reads support the 2026 sample through November 26. The source register lists the retrieval dates, original file hashes and exact request pins. [Source register](docs/SOURCES.md)

## Scope and limits

- This independent research has no affiliation with the named issuers, venues or providers.
- The sample covers selected observable deployments. Robinhood Classic cash credits and unverified deployments are outside scope.
- Actual reinvestment prices, event-level deductions, trading availability and fills remain unknown. The analysis is for research and does not provide investment, legal or tax advice.
- December measurements remain pending beyond the November cutoff. Provider access and historical availability can change.

## License

The [MIT License](LICENSE) covers this project’s code. Third-party filings, data and fonts retain their respective terms.

Part of [Rahil Bhavan's projects](https://github.com/RahilBhavan).
