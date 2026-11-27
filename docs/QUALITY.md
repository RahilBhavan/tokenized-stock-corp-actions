# Quality review, round 2

Reviewer: Claude Opus 5.5 (`claude-opus-5-5`), a different model family from the builder. Rubric version 1.
Reviewed head: `50f79577ba98766acdada456038e5959365362fd`, the round-one repair as published on public `main`. Reviewed 2026-11-27 04:12 UTC.

**Overall 8 / 10, up from 6 in round 1.** Five dimensions score 8, so no single area sets the score. All 10 round-one gaps were addressed. What remains is narrower: one finding the evidence supports but the report understates, one figure caption that claims more than the boundary samples show, thin prior art, stale handoff notes and framing on two cards.

| Dimension | Round 1 | Round 2 | One-line reason |
| --- | ---: | ---: | --- |
| Answer | 6 | 8 | The headline now gives clear split and dividend answers with per-product timing verdicts. "Ex-date overnight session" is ambiguous to a stranger, and the xStocks amount finding is narrower than the evidence. |
| Evidence | 8 | 8 | It now has both price conventions, the RHJ 30% rows and cited timing terms (spot-checked). The xStocks 70% scenario skips two AAPLx rows that match it exactly, and the figure states a continuous pause. |
| Reproducibility | 9 | 9 | Every public and cached replay matched byte for byte, live checks matched and failures exit nonzero. A stranger cannot re-derive three Apple gross yields. |
| Usefulness | 7 | 8 | The pause durations, the Coinbase +4 day lag and the SPYx +43 day lag are surfaced, and prior art is named. It omits the nearest analytic prior art and gives no search scope. |
| Completeness | 8 | 9 | The brief is delivered, and the RHJ and ex-adjusted gaps are closed. December waits only on the calendar. |
| Documentation | 8 | 8 | RESULTS now opens with a plain summary and the docs agree with the code. STATE and HANDOFF still describe the repair as uncommitted. |
| Post kit | 6 | 8 | There are four rendered cards of 14–16 words, each making one claim, with tested word cap, contrast and alt text. The SPYx framing leaves out the pay date, card 4 needs decoding and the draft links are imprecise. |
| Code | 8 | 9 | Captions are derived from rows, axes are guarded and there are SVG behaviour tests. The card alt text is hardcoded and one guard is coupled across products. |

Pending December captures (time) and Rahil's design and posting decisions did not lower any score. The MIT license decision and the GitHub publication are complete and were not re-opened.

## Commands run and outcomes

Clean `git archive` export of the reviewed head, Python 3.14.8, librsvg 2.63.3 with Cairo 1.18.6, Pango 1.58.2, HarfBuzz 14.6.0 and Fontconfig 2.18.3.

| Command | Outcome |
| --- | --- |
| `python3 -m unittest discover -s tests -v` (clean) | 22 tests OK, 9 skip entries (original-capture tests), as HANDOFF states |
| `python3 scripts/verify_results.py` | Exit 0. 16 + 14 + 2 + 14 = 46 rows checked; measured keys equal the 22 request pins |
| `python3 scripts/dividend_scenarios.py` | Exit 0. Output is identical to the RESULTS table (also enforced by `test_report_table_matches_public_calculations`) |
| `python3 scripts/render_summary.py --svg --output data/summary.svg` | Exit 0 |
| `render_summary.py --output … --cards-dir …` then `cmp` | `docs/summary.png` and all four `posts/cards/*.png` byte-identical |
| `fetch_evidence.py materialize <authorized originals>` then `sha256sum -c` per section | 30 files materialized; repair, slice1, slice2, slice3 all OK |
| `python3 -m unittest discover -s tests` (with cache) | 28 tests OK, no skips |
| `python3 scripts/replay.py` | Exit 0; five slice-1 rows reproduced |
| The four `audit.py replay … \| cmp …` checks from SOURCES#fetch-and-replay | All identical; exit 0 |
| `verify_results.py --live` for `AAPL-2026-11-12-coinbase-base`, `SOXX-2026-11-05-ondo-bnb`, `COST-2026-11-24-xstocks-eth`, `SNDK-2026-11-20-rhj-rh` | All four matched public historical RPC |
| `dividend_scenarios.py --live-close` for COST-2026-11-24, MSFT-2026-11-19, AAPL-2026-11-12 | All matched the published gross yields at the exact Nasdaq close dates |
| `dividend_scenarios.py --live-close AAPL-2026-05-11` | Exit 1, "No usable close", as HANDOFF documents (a handled source failure) |
| Public GitHub raw copy of `posts/cards/split-day.png` at the reviewed SHA | Byte-identical to the local file; the public repo is at the reviewed head |
| Scan of the tracked tree for local absolute paths, private hosts and contact details | None found |

## Independent arithmetic

Python `Decimal` on the published integer multipliers:

- SOXXon: 1,000,787,897,698,614,475 × 3 − 3,002,363,693,095,843,300 = 125 wei. 125 / 3,002,363,693,095,843,425 ≈ 4.16 × 10⁻¹⁷ ✓.
- Ondo BNB pause boundaries: Nov 5 01:00:00 UTC to 18:08:09 UTC = 17h 08m 09s ✓; Nov 20 01:00:00 to 16:44:25 UTC = 15h 44m 25s ✓.
- Ex-adjusted conversion `D/(P−D) = (D/P)/(1−D/P)`: COST 273.24644 → 280.92255 gross; × 0.7 = 196.64578 ✓. Ondo COST 195.21044 − 196.64578 = −1.43535 ✓; versus cum-close 191.27251, +3.93793 ✓.
- Calendar offsets: Sep 18 → Oct 31 = 43 days ✓; Nov 12 → Nov 16 = 4 ✓; Nov 18 → Dec 10 = 22 ✓; Nov 23 → Dec 4 = 11 ✓. The latest November overnight update (RHJ AAPL 21:13:20 EST) is 73m 20s after 20:00, so "first 74 minutes" ✓. The xStocks guide time for the Nov 12 ex-date is Nov 13 00:30 UTC, 23 h after the 01:30 UTC Nov 12 activation ✓.
- Counts: 16 historical rows across 7 events, 6 measured follow-ups, 1 open row and 7 pending = 14 queue rows ✓.

**New finding the report understates.** Observed AAPLx bps minus 0.7 × published gross yield:

| AAPLx ex-date | Residual vs 70% at prior close (bps) |
| --- | ---: |
| Feb 9 (applied on pay day) | −0.301911 |
| May 11 | −0.000000002 |
| Aug 10 | −0.000000005 |
| Nov 12 | +0.001016 |

May and Aug match to 8 decimals, the same as MSFTx (+0.000000007) and COSTx (+0.000000001). The report applies the 70% scenario to MSFTx and COSTx only and calls the other xStocks rates unverified. Applied consistently, the finding is "4 of 6 sampled xStocks dividend updates", with two exceptions worth stating. In February the implied reference price is about $291.57, against a $278.12 prior close, which fits a pay-day price. That price is not verified.

## Source spot checks

Fetched November 27, 2026 UTC from the cited public URLs:

- **xStocks multiplier guide:** "00:30 UTC the day immediately following the 'Ex date'" ✓. The dividend guide says reinvestment is "net of applicable withholding taxes" and gives no number ✓, as RESULTS says.
- **Ondo Corporate Actions:** "trading may be paused 7:50:00pm-8:10:00pm the day before the dividend ex-date", with the ETF exception ✓. **Ondo Fees and taxes:** 30% for U.S. company dividends ✓.
- **Coinbase Apple CB Certificates prospectus:** 30% withholding for non-U.S. holders, a 5.0% distribution fee on gross, and "The Issuer shall determine the effective date of any adjustment" ✓.
- **RHJ November 9 supplement:** §8.4 replaces Condition 10.1. The issuer may "pre-fund such purchase from its own resources in anticipation of its receipt". The amendments apply to Existing Products ✓.
- All cited timing and term URLs, the B20 spec commit, RWA.xyz and the public repository returned HTTP 200.

## Red team

**What is now strong.** The README answers both halves of the question in two short paragraphs. The per-row timing verdicts cite each issuer's own rule, including RHJ's prefunding option and Coinbase's issuer-discretion clause. The COST special dividend is shown under both price conventions, and the chart places the Ondo observation between them, which is the honest framing. The pause and lag findings an RWA risk team would act on are now in the README. Five evidence layers stay separate, and the limits sit beside their claims.

**Remaining material issues.**

1. *Uneven scenario use (evidence, answer).* See the table above. This repeats a round-one pattern (RHJ 30% applied to one row only), now for xStocks.
2. *Figure overstates pause continuity (evidence).* The flags were read at four boundary blocks per asset. "Oracle paused across the open" asserts a continuous state. The text gets this right and the figure does not.
3. *Prior art (usefulness).* A standard search found an RWA.xyz analysis of Robinhood's tokenized stocks, Chainlink's split-handling and staleness guidance, a DeGate explainer of dividend mechanisms, Kraken's xStocks corporate-actions page and Ondo's status page. None of them measures per-block timing or amount accuracy, so the audit's contribution survives. A skeptical reader still expects the nearest work to be named and the search scope stated.
4. *Stale handoff (documentation).* STATE and HANDOFF still describe the repair as waiting for commit, but it is published.
5. *Card framing (post kit).* The SPYx 43-day card omits that the update came one day after SPY paid, which is the parallel fact the Coinbase card does state. "Matched 70% of gross yield" needs translating to "net of 30% withholding".

**Checked and fine.** Coinbase SNDK at 00:00:00 EST counts as on the ex-date, and the README's "on their ex-dates" is literal. The 11-second xStocks offsets are explained by block placement. The "to economic precision" phrasing for the 125-wei residual is backed by the relative figure. The dot plot does not start at zero, which is correct for a position encoding with a labelled axis.

## Post kit check

- There are four cards. The tests' word regex counts 14–16 visible words per card, under the 20-word cap. Text contrast against paper is at least 4.5:1, enforced by `check_contrast`. Each card has `role="img"`, a `desc` and matching alt text in `posts/DRAFTS.md`.
- Each draft makes one claim, and every number appears in RESULTS. Draft 4's link goes to the RHJ section rather than the table with its numbers, and drafts 2 and 3 link to the broad dividend section.
- `docs/summary.png` stays report-only and is labelled so.
- Design approval and posting remain Rahil's.

## Fix list

Details, failure cases and owners are in `QUALITY.json`.

1. **agent:** apply the xStocks 70% scenario to all xStocks equity rows, then rewrite the README, RESULTS and card 4 around 4 of 6 with the two exceptions.
2. **agent:** define the overnight-session timing in plain clock terms in the README lead.
3. **agent:** reword the figure's pause caption to boundary language, or prove continuity from pause-toggle logs.
4. **agent:** expand prior art with the five sources above, access dates and the search scope.
5. **agent:** publish the five cited AAPL closes, or name a second public source, so a stranger can re-derive all gross yields.
6. **agent:** update STATE and HANDOFF to the published 50f7957 and this round, and retitle the METHOD headings by topic.
7. **agent:** add the pay-date context to the SPYx card, put card 4 in withholding terms, and point the draft links at specific anchors.
8. **agent:** derive the card alt text from row data and guard the xStocks card with its own scenario, with a test.
9. **time:** December captures after February 1, 2027 00:00 ET + 32 blocks, plus the SPY December amount from State Street.
10. **rahil:** figure and card design approval, posting, and any timer for the December run.

## Round 1 (historical)

Round 1 scored **6 / 10** on historical head `f06a340b2aef3ca88ccd69881686ad3accf2dde0`, before publication. The scores were Answer 6, Evidence 8, Reproducibility 9, Usefulness 7, Completeness 8, Documentation 8, Post kit 6 and Code 8. Its gaps, all closed or narrowed by `50f7957`, were:

- the "6 of 7 splits" headline;
- no per-product timing verdicts;
- a cum-close-only COST comparator;
- RHJ 30% applied to AAPL only;
- no named prior art;
- dense RESULTS prose and a private review link;
- no 20-word cards and no chart tests;
- hardcoded, unguarded chart captions.

The full round-1 record is in this file's Git history and in `history` in `QUALITY.json`.

## Scope and conduct

The review used a clean export and an authorized local copy of the original captures, bounded keyless public RPC and Nasdaq reads, and public issuer documents. It made no commits, pushes, posts, outreach or transactions, and used no paid keys, Tenderly or timers. Only `QUALITY.json` and this file were changed.
