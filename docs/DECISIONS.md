# Audit decisions

## 2026-11-26

1. Test observability by product before selecting events. A provider outage leaves a read unresolved. Only an attributable contract signal can support an adjustment measurement.
2. For surviving mechanisms, build a sourced historical event inventory and December rerun queue, then measure timing and amount with pinned observations. Require issuer evidence for withholding and record the promised adjustment date separately from the ex-date.
3. Prepare results, chart and drafts after reproducing measurements. Use one independent Sonnet review and allow one repair round. Keep all commits local.

## 2026-11-26 — Slice 1 kill test

- Use Apple's November $0.27 cash dividend as the common sample. Track the State Street SPY September distribution as an additional Ondo Ethereum sample.
- Retain xStocks Ethereum, Ondo BNB Chain and Ethereum oracle samples, Coinbase B20, and Robinhood RHJ. The Ondo Ethereum oracle reverts for the AAPLon key at the tested heights. Do not map that outcome onto BNB Chain or the whole product line.
- Scope out Classic cash dividend credits. Keep Classic split observability unresolved pending an issuer-authoritative deployment and public history. Treat US brokerage documentation as a different product from Coinbase B20.
- Use adjacent historical getters and selected receipts. Wide log calls hit provider caps. Ethereum PublicNode archival access, Robinhood's default state endpoint and several BNB endpoints failed on historical heights. dRPC, Pinax and thirdweb provided the needed keyless state. Ondo's REST shares-multiplier endpoint returned HTTP 403 anonymously.
- Keep issuer schedules, New York session boundaries, record/ex/pay dates and contract-effective timestamps separate. Preserve the xStocks guide/action timing discrepancy for later review.
- Leave net accuracy, full event inventory, chart, draft posts and final handoff for subsequent slices.

## 2026-11-26 — Slice 2 event sample and measurements

- Enumerate the four Apple 2026 Nasdaq cash rows through cutoff. Keep September SPY as a purposeful ETF comparator. Use the returned 50-row RHJ response to identify SOXX and SNDK as its two completed forward splits at cutoff. The initial five split deployments were superseded by the repair below. This is a bounded retrospective sample.
- Make the main result one row per action and deployment. Treat repeated schedules for the same state change as one transition and preserve disputed candidates. Preserve the xStocks issuer timestamp and adjacent getter fallback for older Apple dates after discovery requests returned HTTP 429.
- Apply USD-per-share close comparators and signed errors with event-specific legal inputs. Keep actual executions, unverified deduction rates and source gaps null. Record exact integer split equality separately from displayed bps. For September SPY, preserve read ages and treat the held-quote formula as illustrative.
- The initial queue had four selected December follow-ups across nine deployments. The repair expands coverage. Use discovered update topics and adjacent archive reads on demand. Pin market rows and sponsor distribution data when available. Keep the conditional December 31 SPY date outside the queue until confirmed.

## 2026-11-26 — Slice 3 presentation and November follow-up

- Freeze the chart inputs at the 13 action-by-deployment rows in `b234b0f`. Show split activation offsets on the common market-open clock and the two November Apple scenario differences on a separate signed bps scale. Use Proofline 1.0.0 and text-only X drafts.
- Capture the available COST and MSFT Robinhood Chain checks separately. Use bounded, address-and-topic-scoped reads. Default Robinhood RPC supplied logs, receipts and headers. Exact Pinax archive retries recovered MSFT after rate limits. December pay/process windows remain in the manual queue.
- Use a fresh local run directory for each December capture. Keep the sponsor's conditional December 31 SPY excise distribution outside the queue until confirmed. Confirm the quarterly amount against the sponsor workbook.
- The slice 3 baseline was committed locally as `863634e` for independent review.

## 2026-11-26 — Independent review and authorized repair

Claude Sonnet 5.5 independently reviewed `863634e` and returned **FAIL**. The completed report spans the original review and its final write-up. The subsequent single implementation round does not change the verdict on that commit.

1. **B1, split coverage.** Add archived SOXXon and SNDKon on BNB. Assert exact integer residuals, successful receipt logs and linked state across both pause and apply boundaries. Use six of seven exact and label the reference as the 09:30 ET regular-session open.
2. **B2, discovery.** Scan both Ondo update topics while keeping per-asset filters. A same-block control found PublicNode omitted a known BNB log. Use thirdweb for historical calls and logs, PublicNode for headers. Replay both topics from saved responses.
3. **B3, usable RHJ capture.** Match provider to operation. Mainnet serves wide address/topic windows, headers and receipts. Use serialized Pinax exact-height reads and bounded retry. The checked-in producer reproduced both previous wide spans and both multiplier changes. Nonzero unresolved runs preserve the snapshot and every result row. Bounded targeted public reads and an elapsed-cutoff run established the live proof.
4. **Comparator repair.** A multi-day Nasdaq query with an exact pay-date match fixes Coinbase’s 400. Use Nasdaq’s ETF endpoint for the future SPY comparator. Historical SPY testing found no September closes in that endpoint. Use the available illustrative underlying quote for September and leave ETF net error null.
5. **Sample and attribution.** Add COSTon, COSTx, SPYx and both known MSFT multiplier observations alongside MSFTc in the queue. Scope issuance sources by chain and product, and record explicit exclusion probes. A unique log without attribution stays a candidate. Record the RHJ process-date bounds, protect independently timed xStocks and RHJ observations from unrelated pay-window events and widen the NVDAon scan.
6. **Reporting.** Show per-row ex/pay offsets and case-specific timing references. Retain alternate November Apple close comparisons and implied-price range checks. Report current SPYon heartbeat and deviation metadata, including the 24/7 empty read. Update the figure, four drafts and matching manual commands. A separate verifier checked the repair. The later Opus review is recorded in [Quality review](QUALITY.md).


## 2026-11-27 — Project code license

**Resolved.** Rahil approved the standard MIT License for the project’s code, with the copyright line “Copyright (c) 2026 Rahil Bhavan”. Third-party filings, data and fonts retain their respective terms. [License](../LICENSE)

## 2026-11-27 · Round-one quality repair

Opus’s round-one review scored the historical pre-publication head `f06a340` at 6/10. This repair uses the sanitized public baseline. It reports the economic size of the split residual without inferring its cause. The timing table compares each first changed block with the applicable published reference, including RHJ’s prefunding option. The added dividend sensitivity uses the same cash under two price conventions and keeps the Apple payment-date comparison separate.

The report figure uses the Costco price sensitivity and the split-opening timeline. Four Proofline cards accompany the draft copy. The render uses bundled OFL fonts and the tests parse the SVG for labels, coordinates, bounds, contrast and card words. The report reproduces from the public derived data. Source refetch and exact original replay retain their respective access limits. [Verification and pending decisions](../HANDOFF.md)


## 2026-11-27 · Round-two review and implementation

Claude Opus 5.5 independently scored the published round-one fix at `50f7957` **8/10**. The [round history](../QUALITY.json) records that head. The follow-up uses one scenario for all six xStocks equity dividends, identifies the two Apple exceptions and reports their pay-date sensitivity. SEC filings corroborate the older Apple prices via reader-supplied verification. The original Nasdaq rows remain in authorized storage. The chart now reports sampled pause boundaries and the draft kit uses product-specific observations. [Verification and pending decisions](../HANDOFF.md)

## 2026-11-27 · Round-three review and follow-up

Round three independently scored the published research commit `c114924` at 8/10, after scores of 6 and 8 in the first two rounds. The plateau initially closed the loop. Rahil reopened it to address the agent-owned gaps and seek a fresh independent assessment. The original [scorecard](../QUALITY.json) and [review](QUALITY.md) record the historical verdict.

- Add February, May and August Ondo BNB Apple receipts and the August RHJ Apple receipt. The issuer calendars, timing, magnitudes and archived state support likely attribution. Record the February and May RHJ deployment checks and the limited August Coinbase bookends.
- Credit the October 8 ledger's 0.7× gross-yield result and the overlapping August issuer activation. Compare its Solana readings with the corresponding Ethereum or BNB observations while keeping chain-specific times distinct.
- Separate the two underlying stock splits from the seven deployment observations. Display exact November dividend clock bounds. Label the flags as Ondo BNB oracle pause boundaries, use an error-budgeted scenario tolerance, and keep the X drafts specific to the measured claims. [Method](METHOD.md) · [Verification and decisions](../HANDOFF.md)
