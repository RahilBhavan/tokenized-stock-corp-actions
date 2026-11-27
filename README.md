# Tokenized stock corporate-action audit

This independent audit asks when sampled 2026 stock splits and dividends changed token multipliers on xStocks, Ondo Global Markets, Coinbase B20 and Robinhood Jersey, and how closely those changes matched the underlying actions.

**Splits.** All seven sampled adjustments applied on their New York ex-dates at the declared ratios to economic precision. SOXXon was 125 wei below exactly 3×, a relative shortfall of about 4.16 × 10⁻¹⁷. [Split results](docs/RESULTS.md#splits)

**Dividends.** The sampled November xStocks, Ondo and Robinhood Jersey updates landed around 20:06–21:14 ET on the evening before ex-date, at the start of the overnight session that trades as the ex-date. Coinbase Apple updated on pay day, four days after ex-date. SPYx’s likely September update arrived 43 days after ex-date and one day after SPY paid. Four of six xStocks equity dividend updates matched the prior-close scenario assuming 30% withholding within 0.00000001 bps. February Apple (−0.30191 bps) and November Apple (+0.00102 bps) were the exceptions. Actual withholding remains unknown. [Dates and timing rules](docs/RESULTS.md#dividends) · [Denominator sensitivity](docs/RESULTS.md#dividend-denominator-sensitivity)

![Report figure showing all seven split times relative to the regular open and Costco’s observed Ondo adjustment between the two denominator scenarios.](docs/summary.png)

## Findings

- Ondo’s sampled BNB oracle pause boundaries span 17h 08m for SOXXon and 15h 44m for SNDKon, both across the 09:30 ET regular-session open. [Pause evidence](docs/RESULTS.md#ondo-bnb-oracle-pauses)
- Ondo Apple and Microsoft were within 0.13 bps of the 30%-withheld prior-close scenario. Its Costco update was 3.94 bps above that scenario and 1.44 bps below the ex-adjusted scenario. [Scenario table](docs/RESULTS.md#dividend-denominator-sensitivity)
- The November 26, 2026 cutoff covered 16 historical deployment observations across seven events, plus six November follow-up observations. The follow-up also held one open and seven pending rows. [Report](docs/RESULTS.md) · [Follow-up rows](evidence/repair/december-cutoff.ndjson)

## Prior art

RWA.xyz compares Robinhood’s design with other token models and tracks market size. Chainlink gives split and feed-staleness guidance. DeGate compares dividend mechanisms, Kraken explains xStocks account treatment, and Ondo publishes current halt status. Stork and ClearTrace measure multiplier behavior. A public actions ledger also compares issuer updates with underlying event timing. This audit adds adjacent-block state checks against dated events across four product lines, signed split residuals in integer arithmetic, and dividend comparisons under two reference-price conventions. [Search scope and sources](docs/SOURCES.md#prior-art)

## How it works

`scripts/audit.py` matches dated announcements to public contract logs and adjacent block state. `scripts/replay.py` checks receipts, block ancestry and multiplier arithmetic. `scripts/verify_results.py` checks the published calculations and can re-read a single measured row from the pinned requests.

## Run it

Use Python 3.11+ with IANA timezone data. The clean checks use the standard library and require no credentials or package install. Tests that need the original captures report skips in a clean checkout.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/verify_results.py
python3 scripts/dividend_scenarios.py
python3 scripts/dividend_scenarios.py --xstocks
mkdir -p data
python3 scripts/render_summary.py --svg --output data/summary.svg
```

The offline verifier checks multiplier changes, split exactness and timing. The scenario script regenerates the report’s denominator table using published audit yields. Refetch historical chain evidence for one row with the command below. The provider needs to serve the pinned historical blocks. The command saves fresh matched evidence under ignored `data/fresh/`.

```bash
python3 scripts/verify_results.py --live AAPL-2026-11-12-coinbase-base
```

To check a published gross yield against the exact Nasdaq close when available, run a bounded source refetch.

```bash
python3 scripts/dividend_scenarios.py --live-close COST-2026-11-24
```

A clean checkout includes the derived yields and exact request pins. Dated SEC filings corroborate the February, May and August Apple close inputs. [Recompute those yields from the filings](docs/SOURCES.md#apple-close-corroboration)

Exact historical replay with all issuer and price inputs requires authorized access to the original captures. [Original capture replay](docs/SOURCES.md#fetch-and-replay)

For PNGs, use `rsvg-convert` with Fontconfig and the bundled OFL fonts. [PNG reproduction and verification](HANDOFF.md#visuals)

### December manual rerun

See the [dated queue and full rerun command](HANDOFF.md#december-manual-rerun). The final scan window ends February 1, 2027 at 00:00 ET, followed by a 32-block confirmation buffer.

## Repository layout

- `docs/` contains the report, methods, sources, chart and reviews.
- `evidence/` contains published results, a capture plan, request pins and original-file hashes.
- `scripts/` contains the capture, replay, verification and rendering tools.
- `tests/` contains local behavior checks and original-capture replay tests.
- `posts/` contains draft copy, alt text and matching social cards.

## Documentation

- [Results](docs/RESULTS.md) gives measurements, scenario comparisons and uncertainty.
- [Method](docs/METHOD.md) lists contract surfaces and measurement rules.
- [Sources](docs/SOURCES.md) records provenance, capture hashes and access.
- [Decisions](docs/DECISIONS.md) records design choices and the independent review history.
- [Quality review](docs/QUALITY.md) records the final 8/10 score and remaining findings.
- [Draft posts and cards](posts/DRAFTS.md) are available for design review.

## Sources

Issuer releases, filed offering terms, exchange notices, reference prices and public chain reads support the 2026 sample through November 26. The source register lists the retrieval dates, original file hashes and exact request pins. [Source register](docs/SOURCES.md)

## Scope and limits

- This independent research has no affiliation with the named issuers, venues or providers.
- The sample covers selected observable deployments. Robinhood Classic cash credits and unverified deployments are outside scope.
- Actual reinvestment prices, event-level deductions, trading availability and fills remain unknown. The analysis is for research and does not provide investment, legal or tax advice.
- December measurements remain pending beyond the November cutoff. Provider access and historical availability can change.

## License

The [MIT License](LICENSE) covers this project’s code. The bundled fonts use the SIL Open Font License. Third-party filings and data retain their respective terms.

Part of [Rahil Bhavan's projects](https://github.com/RahilBhavan).
