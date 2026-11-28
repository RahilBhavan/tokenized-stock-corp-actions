# Quality review, round 6

- Rubric version 1. Reviewer: claude-opus-5-5 (builder: a different model family). Reviewed head `18f2629571c370a5e2b7ec50b52230425a79203e` (clean, equal to origin/main). Reviewed at 2026-11-28T21:22:19Z.
- Scope: wrote only `QUALITY.json` and this file. Heavy runs went through the workload gate. Network reads: one `verify_results.py --live` and one `--live-close`. The authorized originals were copied into a scratch clone for the mutant runs and deleted afterwards.

**Overall 9/10 (rounds 6, 8, 8, 9, 9, 9).** The round-five evidence and answer gaps are closed, and I verified the 'exactly 70% at eight decimals' claim from the source closes myself. Evidence and Post kit rise to 10. Three agent items hold it at 9: a small dividend sample that earlier 2026 events could widen now, one SOURCES paragraph that predates the committed closes, and one untested domain guard.

| Dimension | R5 | R6 | One-line reason |
| --- | ---: | ---: | --- |
| Answer | 9 | 10 | One answer line now covers both timing and magnitude. |
| Evidence | 9 | 10 | 70% claim tied to unrounded closes, shown in its own column and tested; I recomputed all six. |
| Reproducibility | 10 | 10 | Clean clone 33 tests (9 skips) OK; verifier 50 rows; both tables match RESULTS; live row and live close matched. |
| Usefulness | 9 | 9 | Confirms and extends the October ledger; sample could be widened now with earlier 2026 events. |
| Completeness | 10 | 10 | Brief delivered; December waits on dates. |
| Documentation | 9 | 9 | SOURCES still describes the scenario script as using only published yields. |
| Post kit | 9 | 10 | Draft 4 and card alt text carry the unrounded-close qualifier; one claim per draft. Design approval is Rahil's. |
| Code | 10 | 9 | 10/12 fresh mutants killed; zero-yield boundary untested (rounding survivor is equivalent). |
| **Overall (lowest)** | **9** | **9** | |

## Commands run

| Check | Result |
| --- | --- |
| Fresh clone `python3 -m unittest discover -s tests` | 33 tests, 9 skipped, OK (39 OK with originals) |
| `verify_results.py` | 16 + 4 + 14 + 2 + 14 rows checked, exit 0 |
| `dividend_scenarios.py`, `--xstocks`, `render_summary.py --svg` | exit 0; xStocks table equals RESULTS verbatim |
| `verify_results.py --live AAPL-2026-11-12-coinbase-base` | Matched live chain evidence |
| `dividend_scenarios.py --live-close COST-2026-11-24` | Matched Nasdaq gross yield |

## Fresh mutants (13; 12 applied; each reverted, tree clean)

10 killed, including the Nov Apple close, the ex-adjusted formula, the Coinbase 65% fraction, the yield-consistency check, the SPY exclusion, the measured-status filter, the Ondo window edge, the 00:30 UTC guide, the ex-day verdict and the pay-delta sign. Survivors: the zero-yield domain edge (real) and ROUND_HALF_UP (equivalent on data).

## Round-5 gaps

| Gap | Status |
| --- | --- |
| Evidence: 'exactly 70%' vs rounded table | Closed |
| Answer: timing-only line | Closed |
| Documentation: HANDOFF count, ROADMAP, STATE | Closed |
| Completeness: December (time) | Open, not scored |
| Post kit: design approval (Rahil) | Open, not scored |

## Remaining agent fixes

1. Usefulness: add earlier 2026 dividends of the sampled tokens and report k of n.
2. Documentation: update the SOURCES close paragraph for the committed SOURCE_CLOSES.
3. Code: test a zero gross yield and a half-unit rounding tie.

Rahil: figure and card approval, posting, December capture choice.

---

# Quality review, round 5

- Rubric version: 1
- Reviewer: claude-opus-5-5, a different model family from the builder (GPT-6.2 Sol). Fresh pass; every check was rerun.
- Reviewed head: `5a93b0973e00188ecc3f2935b451ebd5e8cbf603` (clean tree, equal to `origin/main`). Research repair `34a6a3d`; `5a93b09` adds ROADMAP.md only.
- Reviewed at: 2026-11-28T20:02:05Z
- Scope: wrote only `QUALITY.json` and this file. One network read (`verify_results.py --live` over public RPC). Heavy runs went through the workload gate. No rate limit was hit.

**Overall 9/10 (rounds: 6, 8, 8, 9, 9).** The round-four repairs are real: the timing rules are now pinned by the unit suite (15 of 15 fresh mutants killed), STATE has one next action and the README has an answer line. Code rises to 10. The repair's new wording "exactly 70%, to eight decimal places" is true, but only from the unrounded closes: the linked RESULTS table, from rounded yields, shows MSFT 13.496232463 against observed 13.49623247, and RESULTS still says "within 0.000000012 bps". That, a timing-only answer line and two stale doc lines keep it at 9. December is pending on time and does not count.

| Dimension | R4 | R5 | One-line reason |
| --- | ---: | ---: | --- |
| Answer | 9 | 9 | One answer sentence now exists, but it gives timing only; the "how closely matched" half is in the paragraphs below. |
| Evidence | 10 | 9 | New "exactly ... to eight decimal places" claim holds from source closes (I verified) but disagrees on its face with the linked table and the RESULTS wording, and no test asserts it. |
| Reproducibility | 10 | 10 | Clean clone: 31 tests (9 original-capture skips) OK; authorized checkout 37 OK; verifier 50 rows; both tables match RESULTS; figure and four cards byte-identical; live RPC matched. |
| Usefulness | 9 | 9 | Unchanged: confirms and extends the October ledger at 8-dp precision with archive values, RHJ and Coinbase rows; small sample until December. |
| Completeness | 10 | 10 | Brief delivered; December rows wait on dates. |
| Documentation | 9 | 9 | STATE fixed. HANDOFF still cites the old 28-test clean count (now 31); ROADMAP "Current state" lists the round-four gaps as open after they were closed. |
| Post kit | 9 | 9 | Draft 4 is plain; "exactly ... to eight decimal places" needs the source-close footnote to match the linked table. Cards unchanged and byte-identical. |
| Code | 9 | 10 | Window edges, ex-day verdict and the 00:30 UTC guide tested; every mutant I tried is killed by the unit suite; no dead or faked code found. |
| **Overall (lowest)** | **9** | **9** | |

## Commands run

| Check | Result |
| --- | --- |
| Authorized checkout `python3 -m unittest discover -s tests` | 37 tests OK |
| Fresh `git clone` of public main; unit suite | 31 tests, 9 skipped, OK |
| `verify_results.py` | 16 + 4 + 14 + 2 + 14 rows checked, exit 0 |
| `dividend_scenarios.py`, `--xstocks` | Both exit 0; xStocks table equals RESULTS verbatim |
| `render_summary.py --svg`; PNG rebuild and `cmp` | SVG written; `docs/summary.png` and all four cards byte-identical, SHA-256 equal to HANDOFF |
| `verify_results.py --live AAPL-2026-11-12-coinbase-base` | Matched live chain evidence |

## Spot checks

- **70% to 8 dp.** From the wei multipliers, observed steps are whole multiples of 1e-8 bps (6.44347470, 6.03197906, 13.49623247, 191.27250868). From the source closes (293.32, 313.33, 508.29, 1097.91) 0.7 × 10,000 × D / P = 6.443474703, 6.031979064, 13.496232466, 191.272508676; rounded half-up to 8 dp each equals the observed value. February (−0.30191) and November Apple (+0.00102) do not. From the published 8-dp yields, MSFT's scenario rounds to 13.49623246, one unit off: hence the gap.
- **SOXXon split.** Cross-product residual −125 wei; relative −4.163 × 10⁻¹⁷. xStocks and RHJ SOXX residuals 0.
- **November evening range.** Earliest 20:05:52 ET (MSFT Ondo BNB), latest 21:13:20 ET (AAPL RHJ); all Ondo, RHJ and xStocks rows fall between, Coinbase excluded.

## Mutation probe (15 single-line mutants; unit suite, then `verify_results.py`)

All 15 killed by the unit suite: Ondo deadline +600 → +660; window lower edge `<=` → `<`; upper edge `<=` → `<` (both missed by the verifier); ex-day `<` → `<=`; guide 00:30 → 01:30; pay-delta sign; guide-offset sign; exact split with 1,000-wei slack; split cross-product order; bps over `after`; ex-adjusted denominator sign; tolerance ×100; Coinbase 65% → 70%; yield domain guard removed; card match count on the ex-adjusted residual. Tree restored; mutants ran in a scratch copy.

## Round-4 gaps

| Gap | Status |
| --- | --- |
| Documentation: conflicting STATE next actions, round-four record | Closed |
| Code: timing-rule mutants | Closed |
| Answer: no single answer sentence | Partly (timing only) |
| Post kit: Draft 4 over-precise | Partly (plain, but needs the source-close footnote) |
| December events | Open (time) |
| Design approval and posting | Open (Rahil) |

## Remaining gaps

Agent: (1) reconcile "exactly 70% to 8 dp" with RESULTS (source-close 8-dp column, aligned wording, an equality test); (2) add the magnitude clause to the answer line; (3) HANDOFF clean-test count, ROADMAP current state, STATE round-five record. Time: December capture. Rahil: figure and card approval, posting, capture timing. Details in `QUALITY.json`.

---

# Quality review, round 4

- Rubric version: 1
- Reviewer: claude-opus-5-5. The builder was GPT-6.2 Sol, so the reviewer comes from a different model family. Fresh pass; every check was rerun.
- Reviewed head: `a8e0ab67a765c1e10561744c7fca9d60346c49ad`, clean tree, equal to `origin/main`. The research commit is `9b303bd`; `a8e0ab6` changes only STATE and HANDOFF.
- Reviewed at: 2026-11-28T19:05:55Z
- Scope: wrote only `QUALITY.json` and this file. Network reads were two `verify_results.py --live` calls through public RPC. Runs went through the workload gate.

**Overall 9/10 (rounds: 6, 8, 8, 9).** The round-three fixes landed: two splits across seven deployments everywhere, exact evening bounds, the ledger's 0.7× credited, the earlier Apple transitions captured and the tolerance derived. Documentation (two conflicting next actions in STATE), the timing-rule tests, a missing one-line answer and one over-precise draft keep it at 9. December events are pending on time and do not count.

| Dimension | R3 | R4 | One-line reason |
| --- | ---: | ---: | --- |
| Answer | 9 | 9 | Splits and dividends are both answered, with two splits across seven deployments. There is no single answer sentence; the lead is two paragraphs with about ten numbers. |
| Evidence | 9 | 10 | Precision nits fixed. The earlier Apple rows carry "likely" attribution with timing, size and continuity stated next to them. Every number I recomputed matched. |
| Reproducibility | 10 | 10 | Clean export: 28 tests (9 original-capture skips) OK, verifier checks 50 rows, both scenario tables regenerate, SVG renders. Figure and all four cards rebuild byte-identical with rsvg-convert. Live RPC matched two new August rows. |
| Usefulness | 9 | 9 | Prior-art overlap is now stated honestly. The study confirms and extends the ledger rather than overturning it, and the sample is small until December lands. |
| Completeness | 9 | 10 | Earlier Apple history captured for Ondo BNB and RHJ, with exclusions explained. The remaining December rows wait on dates. |
| Documentation | 8 | 9 | Agent names removed. STATE now gives two different next actions in consecutive paragraphs, and STATE/HANDOFF/README still describe round four as pending. |
| Post kit | 8 | 9 | Card 1 and card 4 fixed and clear. Draft 4's "within 0.000000012 basis points" is noise for a general reader. |
| Code | 9 | 9 | Tolerance derived with margin tests; Coinbase fixture recomputes timing. The Ondo window's 10-minute lead edge is untested, and two timing-verdict mutants are caught only by the verifier, not the unit suite. |
| **Overall (lowest)** | **8** | **9** | |

## Commands run

| Check | Result |
| --- | --- |
| `git archive HEAD` into scratch; `python3 -m unittest discover -s tests` | 28 tests, 9 skipped, OK. In the authorized checkout: 34 tests, OK. |
| `verify_results.py` | 16 + 4 + 14 + 2 + 14 rows checked, exit 0 |
| `dividend_scenarios.py`, `--xstocks` | Both tables match RESULTS |
| `render_summary.py --svg`; PNG rebuild and `cmp` | SVG written; `docs/summary.png` and all four cards byte-identical |
| `verify_results.py --live AAPL-2026-08-10-ondo-bnb` and `…-rhj-rh` | Matched live chain evidence for both |
| `dividend_scenarios.py --check-close AAPL-2026-08-10 313.33` | Matched gross yield 8.61711295 bps |
| Spot checks | Ondo BNB Aug: 1.003376073740221058 / 1.002771133005644702 − 1 = 6.032690 bps, 0.00071 above the 6.031979 scenario (0.27 / 313.33 × 0.7). RHJ Aug: 5.660806 bps, 0.37118 below. README's "within 0.13 bps" covers Ondo Apple (≤0.0158) and MSFT Ondo (−0.12254); Costco Ondo +3.93793 / −1.43535. SOXXon split residual −125 wei. |

## Mutation probe (14 single-line mutants; unit suite plus `verify_results.py`)

Killed (13): split residual order, split expected without −1, bps over `after`, ex-adjusted formula, Coinbase 65%→70%, ex-day verdict `<`→`<=` (verifier only), tolerance ×10⁵, xStocks guide 00:30→01:30 (verifier only), implied price without 70%, Ondo pause guard, pay delta sign, net equals gross, exact split with 1,000-wei slack.
Survived (1): Ondo dividend window without the 10-minute lead (`session - 600` → `session`); equivalent on the data because no update falls between 19:50 and 20:00 ET.

## Round-3 gaps

| Gap | Status |
| --- | --- |
| Documentation: stale STATE/HANDOFF, agent names | Partly (names gone; conflicting next actions) |
| Post kit: "7 splits" | Closed |
| Usefulness: understated prior art | Closed |
| Completeness: earlier Apple on Ondo/RHJ | Closed |
| Evidence: evening range and caption | Closed |
| Code: tolerance derivation and fixture | Closed |
| Post kit: card 4 headline and link | Closed |
| December events | Open (time) |
| Design approval and posting | Open (Rahil) |

## Remaining gaps

Agent: (1) one next action in STATE, plus the round-four record in STATE, HANDOFF and README; (2) synthetic timing-rule tests; (3) a one-line answer under the question; (4) plain wording for Draft 4. Time: December capture. Rahil: figure and card approval, posting, capture timing. Details in `QUALITY.json`.

---

# Quality review, round 3 (final)

Reviewer: Claude Opus 5.5 (`claude-opus-5-5`), an independent reviewer from a different model family from the builder. Rubric version 1.
Reviewed head: `c1149241b61626f003f964bd2e5d6a1b417d1fe5`, the round-two implementation as published on public `main` (`origin/main` equals this SHA). Reviewed 2026-11-27 04:41 UTC.

**Overall 8 / 10, the same as round 2 (rounds: 6, 8, 8).** Every round-two agent gap was closed and checked. The research core is now strong: Reproducibility scores 10, and Answer, Evidence, Usefulness, Completeness and Code score 9. Two dimensions set the score. Documentation repeats round two's staleness: STATE and HANDOFF still describe the published commit as waiting for a Git update by an unexplained agent name. The post kit counts "7 splits" when the sample is two stock splits across seven tokens. Both fixes are small text changes.

| Dimension | R1 | R2 | R3 | One-line reason |
| --- | ---: | ---: | ---: | --- |
| Answer | 6 | 8 | 9 | The split and dividend answers are clear and state the overnight timing in clock terms. The README does not say that the 7 split adjustments come from 2 underlying splits. |
| Evidence | 8 | 8 | 9 | All six xStocks rows now use one scenario. The figure uses boundary language. Every number I recomputed matched, and EDGAR confirms the three older Apple closes. Two precision nits remain. |
| Reproducibility | 9 | 9 | 10 | Clean tests, verifier, tables, renders, live chain and close checks, original-capture replays and a **fresh keyless capture** of two cutoff rows all reproduced exactly. Source failures exit 1 with a reason. |
| Usefulness | 7 | 8 | 9 | The prior art is much broader and the contribution is real. It understates that the actions ledger already reports xStocks dividend steps of about 0.7× gross. |
| Completeness | 8 | 9 | 9 | The brief is delivered and the December rows wait only on the calendar. Earlier 2026 Apple adjustments on Ondo BNB and RHJ were left out with no reason given. |
| Documentation | 8 | 8 | 8 | METHOD headings and SOURCES are fixed. STATE and HANDOFF are stale again, and "Astra" and "Sol" are unexplained. |
| Post kit | 6 | 8 | 8 | The cards have 15–17 words, pass the automated checks, link to specific sections and are product-bound. "All 7 sampled splits" needs a footnote, and card 4 says "the scenario" without defining it. |
| Code | 8 | 9 | 9 | Alt text comes from the data and the cross-product guard is gone. Failure-path tests are good. The match tolerance has no stated derivation, and one test fixture contradicts itself. |

Pending December captures (time) and Rahil's design and posting decisions did not lower any score. The public GitHub repository and the MIT license for code only were treated as settled and not reopened.

## Commands run and outcomes

This review used a clean `git archive` export of the reviewed head on disk scratch, Python 3.14.8, and librsvg 2.63.3 with Cairo 1.18.6, Pango 1.58.2, HarfBuzz 14.6.0 and Fontconfig 2.18.3. The two full test suites ran through the shared workload budget. A second export received the authorized original captures through the documented importer.

| Command | Outcome |
| --- | --- |
| `python3 -m unittest discover -s tests -v` (clean) | 26 tests OK, 9 skip entries (original-capture tests, subtests and one class), as HANDOFF states |
| `python3 scripts/verify_results.py` | Exit 0. 16 + 14 + 2 + 14 = 46 rows checked, and the measured keys equal the 22 request pins |
| `python3 scripts/dividend_scenarios.py` and `--xstocks` | Exit 0. Both outputs appear verbatim in RESULTS |
| `render_summary.py --output … --cards-dir …`, then `cmp` | `docs/summary.png` and all four cards are byte-identical. The SHA-256 values equal the HANDOFF table. `--svg` exits 0 |
| `verify_results.py --live` for `AAPL-2026-11-12-coinbase-base`, `AAPL-2026-05-11-xstocks-eth`, `SNDK-2026-11-20-ondo-bnb`, `MSFT-2026-11-19-rhj-rh`, `SPY-2026-09-18-ondo-eth` | All five matched public historical RPC and were saved under ignored `data/fresh/` |
| `dividend_scenarios.py --live-close` for COST-2026-11-24, MSFT-2026-11-19, AAPL-2026-11-12, AAPL-2026-11-12-pay | All four matched the published gross yields at the exact Nasdaq dates |
| `dividend_scenarios.py --live-close AAPL-2026-02-09` | Exit 1, "expected exact Nasdaq close date 2026-02-06. No usable close", a handled and documented failure |
| `--check-close` with the closes from the cited EDGAR filings (278.12, 293.32, 313.33) | All three matched at 8 decimals. The wrong input 313.34 exits 1 |
| December command from HANDOFF with `--as-of 2026-11-01T00:00:00Z` (clean) | Snapshot written, 14 pending rows, capture and replay byte-identical, both exit 0 |
| **Fresh capture** `audit.py capture --group december --target COST-2026-11-24-rhj-rh --target MSFT-2026-11-19-ondo-bnb --as-of 2026-11-26T19:59:00Z` | Exit 0. Both rows are measured (192.88667086 and 13.37368834 bps), and every field shared with the published cutoff rows is identical |
| `fetch_evidence.py materialize <authorized originals>`, then `sha256sum -c` for each section | 30 files. repair, slice1, slice2 and slice3 all OK |
| `python3 -m unittest discover -s tests -v` (with originals) | 32 tests OK, no skips, exit 0 |
| `python3 scripts/replay.py` and the four `audit.py replay … \| cmp …` checks (with `pipefail`) | Exit 0. The historical, December queue, November RHJ and cutoff replays are all byte-identical |
| Public exports compared with the originals, field by field | All four reports have the same target keys and no differing shared fields. The public files only drop source-bearing fields (notices, comparators, terms, candidates) |
| Scan of the tracked tree for local paths, scratch, private hosts and contact details | None found |
| HTTP checks of 10 prior-art URLs, the xStocks and Ondo timing documents and the public repository | All returned 200 |

## Independent arithmetic and red team

**xStocks 4-of-6 against the original closes.** I recomputed with Python `Decimal` from the published wei multipliers and the original Nasdaq closes (AAPL 278.12, 293.32, 313.33 and 355.63; MSFT 508.29; COST 1097.91). Observed minus `10,000 × 0.7 × D / P` gives:

| Event | Residual (bps) |
| --- | ---: |
| Feb 9 AAPL | −0.3019 |
| May 11 AAPL | −3.4 × 10⁻⁹ |
| Aug 10 AAPL | −3.6 × 10⁻⁹ |
| Nov 12 AAPL | +1.016 × 10⁻³ |
| Nov 19 MSFT | +4.3 × 10⁻⁹ |
| Nov 24 COST | +4.4 × 10⁻⁹ |

The report's claim that "recomputing from the source closes gives the same four matches" holds. The matches are about 4 × 10⁻¹³ relative, not wei-exact, which leaves the 1 × 10⁻⁸ bps tolerance about 2× headroom (code gap). The February pay-date check holds too. The TD filing's AAPL call threshold of $248.6435 at 95% implies a $261.73 Initial Value, and 1,820 / 261.73 = 6.95373 bps, 0.71170 above the observed change. November pay close: 1,890 / 352.78 = 5.35745 bps ✓.

**Other numbers checked.** All of the following match:

- SOXXon is 125 wei short.
- Coinbase 65%: 4.93490, residual +0.06899.
- Ondo COST lies between the two scenarios (+3.93793 / −1.43535).
- "Within 0.13 bps" for Ondo AAPL and MSFT (−0.01014 and −0.12254).
- "Ex-adjusted farther in all six".
- Calendar offsets: 43, 4, 22 and 11 days.
- Counts: 16 rows across 7 events, plus 6 measured, 1 open and 7 future.
- The figure points sit at their encoded positions, which the tests also enforce.

**EDGAR corroboration.** I fetched the three cited 424B2 filings with a generic client and found the dated sentences: "The closing value of Apple Inc. on February 6, 2026 was $278.12", "…on May 8, 2026 was $293.32" and "…on August 7, 2026 was $313.33". This closes the round-two reproducibility gap without redistributing Nasdaq rows. The "price implied by 70% cash" column restates those closes to the cent for the exact-match rows. These are single derived facts, and EDGAR corroborates them, so I do not count them as a rights problem.

**Rights.** The redistribution review gives a basis for each source family. All 30 original files stay out of the public tree. The public reports are field-subsets of the originals, with nothing added. The bundled fonts carry OFL texts. The code is MIT. I found no material rights issue.

**New findings (see `QUALITY.json` for the fixes):**

1. *"7 splits" (post kit, answer).* The sample has two underlying splits (SOXX and SNDK) across seven deployments. The card, draft 1, the figure headline and the README count seven splits without saying so.
2. *Prior art understated (usefulness).* The public sample of the US Tech Automations actions ledger lists a "step vs gross" value of 0.7 for xStocks AAPLx, NVDAx and GOOGLx. It includes the same Aug 10 AAPLx transition, 1.0026642076 → 1.0032690125 at 2026-08-08 00:30 UTC, which agrees with this audit's wei values and timestamp. The audit still goes clearly further: the ledger has UNKNOWN for Coinbase and Robinhood and lacks Ondo's previous values. The credit should still be explicit.
3. *Earlier Apple dividends on Ondo and RHJ (completeness).* Pre-November multipliers of 1.000566… (RHJ) and 1.003376… (Ondo BNB) show earlier adjustments on surfaces the study can read. METHOD excludes them without saying why.
4. *Stale STATE and HANDOFF (documentation).* Both still say the Git update is pending for the published commit, and both use internal agent names.

**Checked and fine.**

- The overnight timing is now stated in clock terms.
- The figure's pause caption uses boundary language.
- Draft links resolve to specific headings.
- The SPYx card states the pay-date context.
- The Coinbase and SPYx alt text comes from the timing fields.
- The xStocks card guard uses the xStocks rows only, which a test checks.
- The 30% xStocks figure is labelled as an assumption ("Actual withholding remains unknown"). Given a match of about 4 × 10⁻¹³ relative, that is careful rather than foggy.

## Post kit check

- Four cards with 15, 16, 17 and 16 visible words (the test regex), all under the cap of 20.
- Text contrast is at least 4.5:1 and marks are at least 3:1, as the tests enforce.
- Each card has `role="img"` and a `desc` that equals the alt text in `posts/DRAFTS.md`.
- All four draft links resolve to RESULTS headings, and every number appears in RESULTS.
- Remaining agent fixes: the "7 splits" framing and the meaning of "the scenario" on card 4.
- Design approval and posting are Rahil's.

## Fix list

The owners, failure cases and exact fixes are in `QUALITY.json`.

1. **agent:** make STATE and HANDOFF current without a pending-commit clause, replace "Astra" and "Sol" with roles, and point the docs indexes at round 3.
2. **agent:** reframe the splits as "2 stock splits, 7 tokens" on the card, in draft 1, in the figure headline and in the README, with a test.
3. **agent:** credit the ledger's xStocks 0.7 step-vs-gross ratio and list this audit's differentiators.
4. **agent:** capture the August (and May) Apple rows on Ondo BNB and RHJ, or document why they were excluded.
5. **agent:** give the exact 20:05:52–21:13:20 range and name the Ondo BNB oracle in the figure's pause caption.
6. **agent:** document and test the match tolerance, and fix the inconsistent Coinbase test fixture.
7. **agent:** make card 4 self-explanatory and link draft 4 to `#xstocks-equity-dividend-checks`.
8. **time:** run the December captures after February 1, 2027 00:00 ET + 32 blocks, and take the December SPY amount from State Street.
9. **rahil:** approve the figure and card designs, decide on posting, and decide on any timer for the December run.

## Rounds 1 and 2 (historical)

- **Round 1** scored **6** on `f06a340b2aef3ca88ccd69881686ad3accf2dde0` (pre-publication). Its gaps were the "6 of 7 splits" headline, missing per-product timing verdicts, a COST comparator that used only the prior close, RHJ 30% applied to AAPL only, no named prior art, dense prose with a private link, and untested charts and cards.
- **Round 2** scored **8** on `50f79577ba98766acdada456038e5959365362fd`. Its gaps were uneven use of the xStocks scenario, ambiguous "overnight" wording, a continuous-pause claim in the figure, thin prior art, Apple closes that could not be re-derived, stale STATE and HANDOFF, and card framing and links.

`c1149241` closes all of round two's gaps except the recurring STATE and HANDOFF staleness. The full earlier records are in this file's Git history and in `history` in `QUALITY.json`.

## Scope and conduct

The review used a clean export, an authorized local copy of the original captures through the documented importer, bounded keyless public RPC, Nasdaq and SEC reads, and public issuer and prior-art pages. All scratch work ran on disk outside the repository. It made no commits, pushes, posts, outreach or transactions, and used no paid keys, Tenderly, timers or delegation. Only `QUALITY.json` and this file were changed.
