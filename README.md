# Tokenized stock corporate-action audit

This independent audit asks when sampled 2026 stock splits and dividends changed token multipliers on xStocks, Ondo Global Markets, Coinbase B20 and Robinhood Jersey, and how closely those changes matched the underlying actions.

**Answer.** In the sampled 2026 events, every split landed on its ex-date at its declared ratio, and the sampled November dividends landed the evening before ex-date on xStocks, Ondo and Robinhood Jersey and on pay day for Coinbase. The three Q1 xStocks equity updates landed on or after pay day. Four of six core xStocks dividend updates equalled 70% of prior-close gross yield at eight decimals, and Ondo's four Apple updates and November Microsoft sat within 0.13 bps of the 30%-withheld scenario. Detail and exceptions follow.

**Splits.** Two underlying splits (SOXX 3:1 and SNDK 8:1) reached seven token deployments. All seven deployments adjusted on their New York ex-dates at the declared ratios to economic precision. SOXXon was 125 wei below exactly 3×, a relative shortfall of about 4.16 × 10⁻¹⁷. [Split results](docs/RESULTS.md#splits)

**Dividends.** The sampled November xStocks, Ondo and Robinhood Jersey updates landed between 20:05:52 and 21:13:20 ET on the evening before ex-date, at the start of the overnight session that trades as the ex-date. Coinbase Apple updated on pay day, four days after ex-date. SPYx’s likely September update arrived 43 days after ex-date and one day after SPY paid. Four of six core xStocks equity dividend updates were exactly 70% of prior-close gross yield, to eight decimal places in bps, computed from the unrounded source closes; February Apple (−0.30191 bps) and November Apple (+0.00102 bps) were the exceptions. Extending the xStocks check across all 13 pre-December 2026 dividends on the sampled Ethereum tokens (`AAPLx`, `MSFTx`, `COSTx`, `NVDAx`) confirms the pattern: **9 of 13** matched 70% to eight decimal places (**0 of 3** in Q1, when all three applied on or after pay day, versus **9 of 10** from May onward, when all 10 applied on the prior trading-day evening, with November Apple the sole post-April exception). Actual withholding remains unknown. [Dates and timing rules](docs/RESULTS.md#dividends) · [Denominator sensitivity](docs/RESULTS.md#dividend-denominator-sensitivity) · [Expanded 13-event xStocks check](docs/RESULTS.md#expanded-2026-xstocks-equity-check-13-events)

![Report figure showing the timing of two stock splits across seven deployments relative to the regular open and Costco’s observed Ondo adjustment between the two denominator scenarios.](docs/summary.png)

## Findings

- Ondo’s BNB oracle pause flag spans 17h 08m 09s for SOXXon and 15h 44m 25s for SNDKon between the sampled boundaries, both across the 09:30 ET regular-session open. [Pause evidence](docs/RESULTS.md#ondo-bnb-oracle-pauses)
- All four sampled Ondo Apple updates and November Microsoft were within 0.13 bps of the 30%-withheld prior-close scenario. Its Costco update was 3.94 bps above that scenario and 1.44 bps below the ex-adjusted scenario. [Scenario table](docs/RESULTS.md#dividend-denominator-sensitivity)
- A likely August RHJ Apple dividend update landed one day after payment. The November RHJ Apple update landed five calendar days before payment. The sampled RHJ deployment was unavailable for February and May. [Earlier Apple evidence](docs/RESULTS.md#earlier-apple-dividends)
- The November 26, 2026 cutoff covered 20 historical deployment observations across seven events, plus six November follow-up observations. The follow-up also held one open and seven pending rows. [Report](docs/RESULTS.md) · [Follow-up rows](evidence/repair/december-cutoff.ndjson)

## Prior art

The October 8 US Tech Automations ledger already reported xStocks steps of about 0.7× gross yield, including the August Apple issuer transition, with verdicts against the ex-date regular open. This audit confirms four of six equity updates at eight-decimal bps precision and identifies the February and November Apple exceptions. It adds before-and-after Ondo BNB archive values, including the August Apple event, a likely August RHJ Apple update and measured November RHJ and Coinbase rows. The ledger's public sample reports Coinbase and Robinhood as unknown. Product-specific timing references, exact split integer residuals and dividend denominator sensitivity show how to interpret those measurements. [Verified overlap and contribution](docs/SOURCES.md#prior-art)

## How it works

`scripts/audit.py` matches dated announcements to public contract logs and adjacent block state. `scripts/replay.py` checks receipts, block ancestry and multiplier arithmetic. `scripts/verify_results.py` checks the published calculations and can re-read a single measured row from the pinned requests.

## Run it

Use Python 3.11+ with IANA timezone data. The clean checks use the standard library and require no credentials or package install. Tests that need the original captures report skips in a clean checkout.

```bash
python3 -m unittest discover -s tests -v
python3 scripts/verify_results.py
python3 scripts/dividend_scenarios.py
python3 scripts/dividend_scenarios.py --xstocks
python3 scripts/dividend_scenarios.py --expanded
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

The four earlier Apple follow-up rows can be captured and replayed with public endpoints and the derived yields. Exact replay of the original exports requires authorized access to the original captures. [Earlier Apple capture and replay](docs/SOURCES.md#earlier-apple-source-checks) · [Original capture replay](docs/SOURCES.md#fetch-and-replay)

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
- [Quality review](docs/QUALITY.md) records the independent round-five review (9/10 at `5a93b09`), with the earlier rounds it supersedes.
- [Draft posts and cards](posts/DRAFTS.md) are available for design review.

## Sources

Issuer releases, filed offering terms, exchange notices, reference prices and public chain reads support the 2026 sample through November 26. The source register lists the retrieval dates, original file hashes and exact request pins. [Source register](docs/SOURCES.md)

## Scope and limits

- This independent research has no affiliation with the named issuers, venues or providers.
- The sample covers selected observable deployments. Robinhood Classic cash credits and unverified deployments are outside scope.
- Actual reinvestment prices, event-level deductions, trading availability and fills remain unknown. The analysis is for research and does not provide investment, legal or tax advice.
- December measurements are partial. A December 22 capture adds one measured NVIDIA row, and several payment windows remain open. [Interim capture](docs/RESULTS.md#december-interim-capture) Provider access and historical availability can change.

## License

The [MIT License](LICENSE) covers this project’s code. The bundled fonts use the SIL Open Font License. Third-party filings and data retain their respective terms.

Part of [Rahil Bhavan's projects](https://github.com/RahilBhavan).

## Roadmap

Where this study goes next and what each step needs: [ROADMAP.md](ROADMAP.md).
