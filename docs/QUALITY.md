# Quality review, round 1

Reviewer: Claude Opus 5.5 (`claude-opus-5-5`). This review is independent of the GPT-6.2 Sol builder and the GPT-6.2 Astra orchestrator. Rubric version 1.
Reviewed head: `f06a340b2aef3ca88ccd69881686ad3accf2dde0`. That commit includes the Sol repair (`4ced29e`) that followed Sonnet's FAIL on `863634e`. Reviewed 2026-11-27 03:33 UTC.

**Overall 6 / 10**, set by the lowest dimensions (Answer and Post kit).

| Dimension | Score | One-line reason |
| --- | ---: | --- |
| Answer | 6 | The headline presents a 4e-17 rounding as a split miss and is vague on dividends. Per-product right-day verdicts are missing. |
| Evidence | 8 | Exceptionally well pinned. The COST comparator depends on the reference-price convention, and the RHJ 30% scenario is applied inconsistently. |
| Reproducibility | 9 | Every offline and live reproduction matched byte for byte. The chart fonts sit outside the repo (documented). |
| Usefulness | 7 | The audit itself is new, but no prior art is named and the most useful findings are not in the README. |
| Completeness | 8 | The historical audit and December tooling are done. The RHJ MSFT/COST net scenario is missing. December waits on the calendar. |
| Documentation | 8 | The docs are consistent, current and agree with the code, but dense. There are a few labelling and private-link issues. |
| Post kit | 6 | There is no card of 20 words or fewer; the only image has about 150 words. Two drafts need a footnote. The strongest findings are not posted. |
| Code | 8 | Strong behavioural tests with failure paths. The chart renderer is untested, has hardcoded captions and has unguarded axes. |

Time-only items (December captures) and Rahil-only items (posting, design approval, repo publication, timers) did not lower any score.

## Commands run and outcomes

The reviewer used a clean export of the historical head with Python 3.14.8 and librsvg 2.63.3. Commands below describe that historical layout. For current equivalents see the [source register](SOURCES.md#fetch-and-replay).

| Command | Outcome |
| --- | --- |
| `sha256sum -c SHA256SUMS` in `evidence/{slice1,slice2,slice3,repair}` | All 28 files OK, exit 0 for all four |
| `python3 -m unittest discover -s tests -v` | 23 tests OK in 0.028 s |
| `python3 scripts/replay.py` | Exit 0. Slice 1 five rows reproduced (AAPLx +5.31552866, AAPLc +5.00389302, RHJ +5.24240142, SPYon +17.38737994, AAPLon BNB +5.30436979 bps) |
| `audit.py replay \| cmp evidence/slice2/historical-results.ndjson -` | Identical (16 rows, 7 events, all `measured`) |
| `audit.py replay --group december \| cmp evidence/slice2/december-queue.ndjson -` | Identical (14 rows) |
| `audit.py replay --snapshot evidence/slice3/november-rhj-rpc.json \| cmp …` | Identical |
| `audit.py replay --snapshot evidence/repair/december-cutoff.json \| cmp …` | Identical (6 measured, 1 window_open, 7 pending) |
| `render_summary.py --output data/summary.png; cmp docs/summary.png data/summary.png` | Identical; SHA-256 `3b5eb1f5…af003d` matches HANDOFF |
| README live check, RHJ MSFT + COST capture at `--as-of 2026-11-26T19:59:00Z` (public RPC) | Exit 0; +13.23655196 and +192.88667086 bps; replay `cmp` identical; every field equals the pinned cutoff row |
| README live check, SOXXon + SNDKon BNB capture | Exit 0; residuals −125 and 0; `before_paused: true`, `after_paused: false` for both; replay identical; every field equals the pinned row |
| README SPYx state-only capture with `--scan-utc 2026-10-31T13:40Z..13:50Z` | Exit 0; +17.32042372 bps; replay identical; differs from pinned row only in `planned_windows` (expected from the override) |
| Dead-code scan (each `def` referenced elsewhere in scripts/tests) | No unreferenced functions |

Independent arithmetic (Python `Decimal`):

- AAPL Ondo: 0.189 divided by the November 11 close = 5.31451 bps, so the residual is −0.01014 ✓. AAPL Coinbase: 0.1755 divided by the November 16 close = 4.97477 bps, residual +0.02912 ✓.
- MSFT: 0.98 divided by the MSFT prior close = 19.28033 bps; ×0.7 = 13.49623. xStocks MSFT is exactly that ✓.
- COST: 30 divided by the COST prior close = 273.24644 bps; ×0.7 = 191.27251. xStocks COST is exactly that ✓. With an ex-adjusted reference, 21 divided by the COST prior close less $30 = **196.65 bps**.
- SOXXon: 1,000,787,897,698,614,475 × 3 − 3,002,363,693,095,843,300 = 125 wei ✓. Residual vs prior is −1.249×10⁻¹² bps ✓. Relative to the post value that is about 4×10⁻¹⁷.
- BNB pause durations from the pinned blocks: SOXXon 17h 08m 09s, SNDKon 15h 44m 25s. Both include the regular-session open.

## Red team

**Methods.** The work is sound overall. Five evidence layers are kept apart. Issuer schedule, contract stamp and first changed block are distinguished, and the 11-second gaps are correctly attributed to block granularity. Unattributed logs stay diagnostics, which `test_unique_log_without_attribution_is_a_diagnostic` enforces. Pause flags are checked at both boundaries, and a corrupted pause response invalidates the candidate under test. The Sonnet repair items B1–B3 hold up on rerun.

**Main method gap.** The comparator for "right amount" is net cash ÷ cum-dividend prior close. That choice is harmless for a $0.27 Apple dividend but decisive for a $30 COST special. Ondo BNB's 195.21 bps lies between the cum-close scenario (191.27) and an ex-adjusted scenario (196.65). An adjustment applied at 20:00 ET, the opening of the ex-date overnight session, would naturally reinvest at an ex-dividend price. Presenting "+3.93793" as an error therefore depends on the convention. Add the second convention and relabel.

**Inconsistency.** RHJ AAPL has a 30%-only scenario, but RHJ MSFT and COST are "unknown" under the same Final Terms. By that arithmetic RHJ COST is +1.61 bps and MSFT −0.26 bps.

**Answer framing.** "6 of 7 matched exactly" is literally true. A reader will still assume one split was wrong, when SOXXon's miss is 125 wei of integer rounding. The strongest honest headline is "all seven splits applied the declared ratio on the ex-date (one 125-wei rounding)". The dividend half should state the timing pattern plainly:
- xStocks, Ondo and RHJ applied at the start of the ex-date overnight session.
- Coinbase applied on the pay date, +4 days.
- SPYx applied +43 days after the ex-date.

It should also state the amount pattern: xStocks equals 30%-withheld net to 8 decimals for MSFT and COST. The README currently says "Dividend timing varied by deployment", which is the vague answer the rubric penalises.

**Right day.** The brief asks whether the right day was used. No row compares the observed day with each product's own published timing commitment. The Coinbase reference cell is self-consistency between the issuer record and the block. Whether pay-date reinvestment is what the AAPLc prospectus or B20 spec promises is not cited.

**Numbers in the answer.** Every figure in README, RESULTS, HANDOFF, STATE, the chart and the drafts that I spot-checked matched the replayed NDJSON: 16 rows, 7 events, the 6/1/7 cutoff split, all bps values, offsets, block numbers and the chart SHA. I found no overclaims. The limits (unknown reinvestment prices, deductions, venue fills) sit next to the claims they qualify.

## Post kit check

- `posts/DRAFTS.md` has four text-only drafts. Each links to a RESULTS anchor, and every linked number appears there.
- **No card image exists.** The only visual, `docs/summary.png`, has about 150 words (title, subtitle, 9 row labels, 9 values, axes, 4 caption lines, footer). If it is attached to a post, it breaks the "at most 20 words on any card" rule. The drafts call it report-only, so the rule is met only because no card exists, and the brief expects a card where the point is visible at a glance.
- Draft 2 ("0.010 bps below a stated-rate scenario using the pre-ex-date close") and draft 4 (heartbeat and deviation threshold) need specialist context. Draft 1 makes three claims.
- The repo has no automated chart checks (word count, contrast, axis-domain guards). The HANDOFF reports producer checks only.

## Fix list (owners)

All agent-owned unless marked otherwise. Details are in `QUALITY.json`.

1. Answer: rewrite the README/RESULTS lead and chart title along the lines above.
2. Answer: add a per-product verdict column (on-promise / early / late / no stated rule) with citations to each issuer's timing provision, plus the consequence for underlying × multiplier pricing between ex-date and application.
3. Evidence: add the ex-adjusted reference scenario and rename "error" to "residual vs cum-close scenario".
4. Evidence: compute the RHJ 30%-only scenario for MSFT and COST, or drop the AAPL one, with the reason.
5. Usefulness: name prior art with URLs and access dates, and surface the BNB pause durations (17h08m, 15h44m), the Coinbase +4 day lag and the SPYx +43 day lag as findings.
6. Documentation: add a plain-English summary at the top of RESULTS and annotate "Prior Friday" with "next session = ex-date". Retitle SOURCES and replace the private review link with a summary. Point HANDOFF/STATE to this round.
7. Post kit: one claim per draft, one card of 20 words or fewer per draft rendered by script, and an automated word-count/contrast test. Keep summary.png report-only.
8. Code: derive chart captions from rows, guard or compute axis domains, and add a render test.
9. **time:** December captures after the dates in the README table, final window Feb 1, 2027 00:00 ET + 32 blocks, plus the SPY December amount from State Street.
10. **rahil:** chart and card design approval, posting, repo publication, and any timer.

## Scope and conduct

The review used a clean export and bounded keyless public-RPC reads. It assessed the historical head above. The later publication preparation is outside this score.
