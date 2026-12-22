# Results

- Two underlying splits (SOXX 3:1 and SNDK 8:1) reached seven token deployments. All seven deployments adjusted on their New York ex-dates at the declared ratios to economic precision. Six deployment adjustments were exact, and SOXXon was 125 wei below 3×.
- The sampled Ondo BNB oracle pause boundaries spanned 17h 08m 09s for SOXXon and 15h 44m 25s for SNDKon, both across the regular-session open.
- In November, sampled xStocks, Ondo and Robinhood Jersey dividends applied between 20:05:52 and 21:13:20 ET on the evening before ex-date, at the start of the overnight session that trades as the ex-date. Coinbase Apple applied on pay day, four calendar days after ex-date.
- SPYx’s likely September dividend update landed 43 calendar days after ex-date and one day after payment.
- Four of six sampled xStocks equity dividend updates equalled, at eight decimal places, a prior-close scenario assuming 30% withholding (computed from the unrounded close; within 0.000000012 bps from the rounded published yields). November Apple was 0.00102 bps above it and February Apple was 0.30191 bps below it. All four sampled Ondo Apple updates and November Microsoft were within 0.13 bps of that scenario. Ondo Costco fell between the two price conventions.

The November 26, 2026 19:59 UTC cutoff includes 20 historical deployment observations across seven events and six further November observations across MSFT and COST. The four earlier Apple additions are three Ondo BNB rows and one RHJ row with likely dividend attribution. [Baseline rows](../evidence/slice2/historical-results.ndjson) · [Earlier Apple rows](../evidence/apple-followup/results.ndjson) · [Follow-up rows](../evidence/repair/december-cutoff.ndjson)

![Report figure. Two underlying stock splits reached seven deployments, all on their ex-dates. Both Ondo BNB split adjustments applied after the regular open. For Costco, the Ondo change was 195.21 bps, between the 191.27 bps prior-close and 196.65 bps ex-adjusted scenarios.](summary.png)

## Observability test

**Retain all four product lines on the sampled public deployments.** The same Apple dividend is observable in contract state for Ethereum AAPLx, Ondo's BNB Chain AAPLon oracle, Base AAPLc and Robinhood Chain RHJ AAPL. Ondo's Ethereum oracle also replays a separate SPYon update. Drop Robinhood Classic from the cash-dividend multiplier comparison. Leave Ondo AAPLon on Ethereum unresolved on the sampled oracle. Evidence cutoff 2026-11-26. [Method](METHOD.md) · [Sources](SOURCES.md)

### Underlying events

- **Apple** declared $0.27 per common share on November 2, 2026, payable November 16 to November 12 record holders. Nasdaq explicitly lists November 12 as the ex-date. [Apple release](https://www.apple.com/newsroom/2026/11/apple-reports-fourth-quarter-results/) · [Pinned Nasdaq row inventory](SOURCES.md#original-evidence-inventory)
- **SPY** had a U.S. distribution of $1.888834 per unit, ex and record September 18, 2026, payable October 30, 2026. Use State Street's U.S. listing date for this sample. [Pinned State Street row inventory](SOURCES.md#original-evidence-inventory)

### Observed values

Dates and times in this table are UTC. Values are exact 18-decimal integers divided by 10¹⁸. The bps column is the observed change relative to the prior multiplier.

| Verdict and sample | Prior → effective value | Observed change | Adjacent blocks before → after | First block with new value |
| --- | --- | ---: | --- | --- |
| Retain xStocks Ethereum AAPLx | 1.003269012539818700 → 1.003802303058803200 | +5.31552866 bps | 26,395,581 → 26,395,582 | 2026-11-12 01:30:11 |
| Retain Ondo BNB Chain AAPLon oracle | 1.003376073740221058 → 1.003908301513611930 | +5.30436979 bps | 133,069,296 → 133,069,297 | 2026-11-12 01:06:14 |
| Retain Coinbase Base AAPLc | 1.000000000000000000 → 1.000500389301980219 | +5.00389302 bps | 58,271,536 → 58,271,537 | 2026-11-16 15:58:03 |
| Retain Robinhood Chain RHJ AAPL | 1.000566080061092436 → 1.001090616965388660 | +5.24240142 bps | 112,179,386 → 112,179,387 | 2026-11-12 02:13:20 |
| Retain Ondo Ethereum SPYon oracle | 1.007720910150127119 → 1.009473072784042724 | +17.38737994 bps | 26,000,684 → 26,000,685 | 2026-09-18 00:06:59 |

[Exact requests](../evidence/rpc-requests.json) · [Original RPC inventory](SOURCES.md#original-evidence-inventory)

### Timing and attribution

- **xStocks.** The issuer's keyless history labels the update a dividend and gives activation at November 12 01:30:00 UTC. The schedule transaction in block 26,394,410 was mined November 11 21:35:23 UTC. The first block with the new value arrived 11 seconds after scheduled activation. On the New York clock that activation was November 11 at 20:30 EST, on the evening before the ex-date. Applying the current developer guide's generic 00:30 UTC the day after the ex-date literally to November 12 would give November 13 00:30 UTC, 23 hours later than the case-specific schedule. The guide and historical action differ for this sample. Effective historical policy is unverified. The sources reviewed specify applicable withholding without establishing an AAPLx numerical rate for this event. [History inventory](SOURCES.md#original-evidence-inventory) · [Developer guide](https://docs.xstocks.fi/developers/multipliers)
- **Ondo.** AAPLon's BNB Chain event indexes the issuer-listed Apple token and the observed jump lands at 20:06:14 EST on November 11. The Ethereum SPYon update lands at 20:06:59 EDT on September 17. Both are about seven minutes into the relevant ex-date overnight session under Ondo's 20:00 ET convention. Amount, timing, and direction support dividend attribution. Neither log carries a dividend ID and no issuer event-level reconciliation record was available in the keyless evidence for these two updates. Ondo's stated 30% withholding for U.S. company dividends implies $0.189 per Apple share before any other adjustment. [Corporate actions](https://docs.ondo.finance/ondo-stocks/corporate-actions.md) · [Ondo fees and taxes](https://docs.ondo.finance/ondo-stocks/fees-and-taxes.md)
- **Coinbase.** The pre-announcement was recorded November 12 01:36:05 UTC in block 56,284,948. A legacy and an ERC-8056 log co-emit when the multiplier changes in the November 16 payment-date transaction. Coinbase's action record names a cash dividend and supplies the same announcement and applied timestamps. A historical read at block 56,688,121, the last UTC block on the ex-date, still returns 1.0. The Apple CB Certificates prospectus states 30% withholding, subject to treaty relief, and a 5% distribution fee on gross. Under those stated rates, $0.27 × (1 − 0.30 − 0.05) gives $0.1755 per underlying share. The actual reinvestment execution price and event-level deductions were not verified. [Action record inventory](SOURCES.md#original-evidence-inventory) · [Apple CB Certificates prospectus](https://api.coinbase.com/v1/tokenized-stocks/prospectus/AAPLc.pdf)
- **Robinhood RHJ.** The multiplier was scheduled at November 12 02:03:51 UTC, effective at 02:13:20 UTC, or November 11 at 21:13:20 EST. The issuer's action record labels a completed $0.27 cash dividend and gives a November 16 `processDate`. Keep that API date distinct from the onchain effective timestamp. The API defines `processDate` as a scheduling date and identifies it as the multiplier-effective date for splits. The AAPL Final Terms describe the benefit net of applicable issuer costs and generally 30% withholding on dividend equivalents under section 871(m). The event's realized deduction was not verified. [Issuer action row inventory](SOURCES.md#original-evidence-inventory) · [API schema](https://docs.robinhood.com/chain/stock-token-apis/) · [RHJ AAPL Final Terms](https://cdn.robinhood.com/assets/robinhood/legal/rhj_final_terms_for_tokenised_debt_securities_linked_to_apple.pdf)
- **Robinhood Classic.** The 10-Q distinguishes the June 2025 bilateral Classic product from the July 2026 tokenized debt product. Classic documents cash dividends paid in euros in account history and account position adjustments for splits. The customer terms also refer to burning on close, and the legal risk disclosure describes split rebases. The evidence does not expose a comparable public ex-dividend multiplier for Classic's customer cash credit. **Drop Classic cash dividends** from the audit and leave Classic split deployment and replay unverified. [10-Q](https://investors.robinhood.com/static-files/466e36e8-49f5-42be-ba40-e32c0e3fff7c) · [Classic dividend handling](https://robinhood.com/eu/en/support/articles/corporate-actions-for-stock-tokens/)
- **Ondo Ethereum AAPLon.** The same historical `getSValue(address)` call with this deployment's token as the key reverted `0x470cbf47` at blocks 26,395,134 and 26,431,040. The same oracle demonstrably supports SPYon. The issuer multiplier API returned HTTP 403 without a key, and the Chainlink documents establish an oracle mechanism rather than asset coverage for AAPLon on Ethereum. **Unresolved** for that chain/asset pairing. BNB Chain provides the public historical Apple sample. [RPC evidence inventory](SOURCES.md#original-evidence-inventory) · [API failure inventory](SOURCES.md#original-evidence-inventory)

### Transaction and block pins

| Sample | Announcement/update transaction and block | Effective block hash |
| --- | --- | --- |
| xStocks AAPLx | `0x11d0fbf020ebde6b926889becf4222c684e30908f11b85be397c80ea3f47f999` at 26,394,410 | `0x4e50551688ee63c4f6568f3944dad93d1b5540f3a7b851458ab203f1e6830af6` |
| Ondo BNB Chain AAPLon | `0xf6555b86e5a9cbcd4e53b43aa1d61a76d794a96a4375de4d29559d0d2a0bb9f8` at 133,069,297 | `0xcb7c3609b40d580a21d26a8203912eef960819da8f1ece19558988f2eac5723e` |
| Coinbase AAPLc | `0x194cf3f65e657060df3425c76cf9b03c5cc19ca0c2afe647e4f882c18c50de40` at 58,271,537 | `0x5d5921b8799c53c67a888bd28b7f90a56790e4d97db9aa9d4bef903d40afaeb0` |
| Robinhood RHJ AAPL | `0x0992a1817b01f5721f2e020e877cb8a9345849aa5c3c1090e273b7dd477cf337` at 112,173,984 | `0x85778b755669260a52ce0967e9bd866dfd33610ea80e1e05e116ddfba3d42bd8` |
| Ondo Ethereum SPYon | `0x3a715f60f4ba767c0a522c77575c541a4b9f30bc7820145c2b687d6db87c8a21` at 26,000,685 | `0x775f40bf78d31907ad2d661c1e2b54467faf3563800dc653aeb8320043c50433` |

The keyless test establishes public historical observability on the sampled surfaces. The following sections compare timing and magnitude.

## Splits

For SOXX and SNDK all seven deployment changes fall on the ex-date in New York. The 09:30 ET anchor is the regular-session open. Listed underlyings may trade in earlier sessions. [Nasdaq sessions](https://listingcenter.nasdaq.com/rulebook/nasdaq/rules/Nasdaq%20Equity%201)

| Underlying event | Deployment | Declared ratio | Exact integer match | First changed block ET | From 09:30 ET | Checked against |
| --- | --- | ---: | --- | --- | ---: | --- |
| SOXX Nov 5 | xStocks Ethereum | 3:1 | Yes | 09:00:11 EST | −29m 49s | +11s from issuer record and contract schedule |
| SOXX Nov 5 | RHJ Robinhood Chain | 3:1 | Yes | 09:30:00 EST | 0s | Published split date met, contract stamp matched |
| SOXX Nov 5 | Ondo BNB Chain | 3:1 | 125 wei short | 13:08:09 EST | +3h 38m 09s | No documented split deadline on this surface |
| SNDK Nov 20 | Coinbase Base | 8:1 | Yes | 00:00:00 EST | −9h 30m | Applied timestamp in issuer record and contract stamp matched |
| SNDK Nov 20 | xStocks Ethereum | 8:1 | Yes | 04:30:11 EST | −4h 59m 49s | +11s from issuer record and contract schedule |
| SNDK Nov 20 | RHJ Robinhood Chain | 8:1 | Yes | 09:30:00 EST | 0s | Published split date met, contract stamp matched |
| SNDK Nov 20 | Ondo BNB Chain | 8:1 | Yes | 11:44:25 EST | +2h 14m 25s | No documented split deadline on this surface |

SOXXon moved from **1,000,787,897,698,614,475** to **3,002,363,693,095,843,300** wei. Exactly 3× would be **3,002,363,693,095,843,425** wei. The shortfall is exactly **125 / 3,002,363,693,095,843,425** of the intended post-split multiplier, about **4.16 × 10⁻¹⁷** relative. The signed residual on the pre-split bps basis is about **−1.2490 × 10⁻¹² bps**. The measurements establish the residual. Its cause is unknown. The other six match exactly, including SNDKon’s 10¹⁸ → 8 × 10¹⁸ wei. RHJ SOXX has three logged candidates. Two reconcile to one transition and the intervening proposed value fails the state check. [Historical replay](../evidence/slice2/historical-results.ndjson)

### Ondo BNB oracle pauses

For each asset the archived flag flips 0→1 at the prior evening’s 20:00 EST boundary, is 1 just before application and returns to 0 in the application block. The time between those boundaries is **17h 08m 09s** for SOXXon and **15h 44m 25s** for SNDKon. Both intervals include the 09:30 EST regular-session open. Four block reads per asset establish the flag on either side of each boundary. Intermediate flag changes, venue availability and fills remain unverified.

Both successful receipts include the asset-indexed `CorporateActionApplied` emitted by `0xF4Fd8a1B412633e10527454137A29Db7Aa35F15e`. [Receipt and pause evidence](SOURCES.md#original-evidence-inventory)

| BNB asset | Pause start (UTC) and block | Previous → applied block |
| --- | --- | --- |
| SOXXon | Nov 5 01:00:00 · 131,725,049 | 131,862,087 → 131,862,088 |
| SNDKon | Nov 20 01:00:00 · 134,603,491 | 134,729,357 → 134,729,358 |

- **SOXXon** receipt `0x06094df101fde6dd46d9ad28d6461611780219a812a124d91a9d0aec21b945e4`. Previous and applied block hashes `0xea27a8178c168e5712cb1b3c8ddea2f7b573ed88c99f3096eb34a980d7ee0fb1` → `0xca12ebbe866387ffa7e1d8aadd210caa882f7c594141f148dc1efa70831fbf97`.
- **SNDKon** receipt `0xf4035bb84788500839e8d1ade0b07ad384e8ee3a9a839cd9e6c266dacffc6aa0`. Previous and applied block hashes `0x3b138c92756292aeade9a9300f89fb51a72c44ef5d1199e3dc46f3ec769feea2` → `0x925416034726e4f28251890339f9b38ca66757e61b6b1810f35a88132cda55df`.

## Dividends

Calendar offsets count New York dates from ex-date and pay date. For the November evening samples, “−1” places the change on the prior calendar day within the overnight session. The documented reference differs by product.

| Ex-date | Deployment | First changed block ET | Ex / pay days | Observed bps | Verdict against published timing |
| --- | --- | --- | ---: | ---: | --- |
| AAPL Feb 9 | xStocks Ethereum | Feb 12 18:55:11 EST | +3 / 0 | 6.24203 | Later than current generic guide. Pay day, 11s after issuer activation. |
| AAPL Feb 9 | Ondo BNB | Feb 8 20:05:52 EST | −1 / −4 | 6.55974 | Within current documented possible halt window. Likely attribution. |
| AAPL May 11 | xStocks Ethereum | May 8 22:30:11 EDT | −3 / −6 | 6.44347 | Earlier than current guide. Prior Friday, next trading session = ex-date. |
| AAPL May 11 | Ondo BNB | May 10 20:05:50 EDT | −1 / −4 | 6.45612 | Within current documented possible halt window. Likely attribution. |
| AAPL Aug 10 | xStocks Ethereum | Aug 7 20:30:11 EDT | −3 / −6 | 6.03198 | Earlier than current guide. Prior Friday, next trading session = ex-date. |
| AAPL Aug 10 | Ondo BNB | Aug 9 20:05:53 EDT | −1 / −4 | 6.03269 | Within current documented possible halt window. Likely attribution. |
| AAPL Aug 10 | RHJ Robinhood Chain | Aug 14 11:12:46 EDT | +4 / +1 | 5.66080 | One day after underlying payment. Contract activation matched. Likely attribution. |
| SPY Sep 18 | Ondo Ethereum | Sep 17 20:06:59 EDT | −1 / −43 | 17.38738 | Within documented possible halt window, subject to ETF exceptions. |
| SPY Sep 18 | xStocks Ethereum | Oct 31 09:45:11 EDT | +43 / +1 | 17.32042 | Later than current guide if September attribution holds. |
| AAPL Nov 12 | xStocks Ethereum | Nov 11 20:30:11 EST | −1 / −5 | 5.31553 | Earlier than current guide. Activation scheduled 23h before that reference. |
| AAPL Nov 12 | Ondo BNB | Nov 11 20:06:14 EST | −1 / −5 | 5.30437 | Within documented possible halt window. |
| AAPL Nov 12 | Coinbase Base | Nov 16 10:58:03 EST | +4 / 0 | 5.00389 | No fixed rule. Pay day, matching issuer action and applied block. |
| AAPL Nov 12 | RHJ Robinhood Chain | Nov 11 21:13:20 EST | −1 / −5 | 5.24240 | Early vs payout. Terms permit prefunding. Contract activation matched. |
| MSFT Nov 19 | Ondo BNB | Nov 18 20:05:52 EST | −1 / −22 | 13.37369 | Within documented possible halt window. |
| MSFT Nov 19 | RHJ Robinhood Chain | Nov 18 20:15:47 EST | −1 / −22 | 13.23655 | Early vs payout. Terms permit prefunding. Contract activation matched. |
| MSFT Nov 19 | xStocks Ethereum | Nov 18 20:30:11 EST | −1 / −22 | 13.49623 | Earlier than current guide. Activation scheduled 23h before that reference. |
| COST Nov 24 | Ondo BNB | Nov 23 20:06:02 EST | −1 / −11 | 195.21044 | Within documented possible halt window. |
| COST Nov 24 | RHJ Robinhood Chain | Nov 23 20:15:50 EST | −1 / −11 | 192.88667 | Early vs payout. Terms permit prefunding. Contract activation matched. |
| COST Nov 24 | xStocks Ethereum | Nov 23 20:30:11 EST | −1 / −11 | 191.27251 | Earlier than current guide. Activation scheduled 23h before that reference. |

### What the timing references establish

- **xStocks** currently specifies 00:30 UTC on the day after ex-date. Each sampled first changed block arrived 11 seconds after the case-specific issuer or contract activation. The generic guide differs from every sampled activation. Its applicability to the historical events is unverified. Earlier Apple rows and September SPYx use issuer activation and adjacent state. [xStocks multiplier guide](https://docs.xstocks.fi/developers/multipliers.md) · [Original evidence inventory](SOURCES.md#original-evidence-inventory)
- **Ondo** describes a possible 19:50–20:10 ET halt around the 20:00 start of its ex-date overnight session, with exceptions when an ETF amount arrives late. The observed dividend updates fit that window, including the three earlier Apple updates, 350–353 seconds after 20:00 ET. This uses the current published clock for comparison. The guide describes an operating practice without promising a hard block-level deadline. [Ondo corporate actions](https://docs.ondo.finance/ondo-stocks/corporate-actions.md)
- **Coinbase** treats distributions on receipt and gives the issuer discretion over the adjustment’s effective date in Apple CB Certificates conditions 4.1 and 6.1(i). The B20 spec supports scheduled and immediate changes. Apple’s November application is consistent with receipt-based reinvestment, with no fixed pay-date rule or independently observed receipt of the cash. [Coinbase timing sources](SOURCES.md#dividend-terms-and-timing)
- **RHJ** applies the multiplier upon payout or earlier if it elects to prefund, per Condition 10.1 as replaced by the November 9 supplement, which also addresses outstanding products. The November AAPL, MSFT and COST rows applied before payout, consistent with the timing allowed for prefunding. The underlying purchases and actual prefunding are unverified. Its cash `processDate` is a scheduling field. The observed November 16, December 10 and December 4 process dates happen to coincide with the underlying payment dates for AAPL, MSFT and COST. Use the contract timestamps for actual multiplier activation. [RHJ timing sources](SOURCES.md#dividend-terms-and-timing)

If an underlying quote goes ex-dividend while its multiplier is still unchanged, an underlying-price × multiplier quote continues using the old units per raw token. Holding the ex-price fixed, the gap to the later formula value is the ex-price times the multiplier increase. That gap describes the formula alone. Other pricing inputs, quote availability and actual fills can differ. [Ondo feed example](#ondo-total-return-price-path)

### Earlier Apple dividends

**Ondo BNB.** The February, May and August receipts each contain one asset-indexed `SValueUpdated` matching adjacent oracle state. The changes are 0.01580, 0.01264 and 0.00071 bps above the 70% prior-close scenario, respectively. Timing, direction, magnitude and continuity to the November starting value support likely attribution. The February 5 probe returned `AssetNotFound()` for this oracle key, but it was registered by the February 8 evening transition. The current timing guide and rates are comparison inputs. The logs do not identify a dividend or establish realized deductions.

**RHJ August.** The Aug 14 receipt scheduled the sole matching state transition in the combined ex-date and payment scan. It applied at 11:12:46 EDT, 9m 40s after scheduling and one calendar day after Apple paid. The previous value was 1.0, the new value carried forward to the November transition, and its 5.66080 bps increase was 0.37118 bps below the 70% prior-close scenario before any issuer costs. That supports likely attribution to the $0.27 August dividend. The issuer endpoint's observed process-date coverage starts in October, so there is no issuer-confirmed August action ID or process date in this evidence.

| Deployment and ex-date | Adjacent blocks | Prior → effective value |
| --- | --- | --- |
| Ondo BNB · Feb 9 | 80,118,989 → 80,118,990 | 1.001467213276124104 → 1.002124149779336411 |
| Ondo BNB · May 11 | 97,564,549 → 97,564,550 | 1.002124149779336411 → 1.002771133005644702 |
| Ondo BNB · Aug 10 | 115,021,839 → 115,021,840 | 1.002771133005644702 → 1.003376073740221058 |
| RHJ · Aug 10 | 36,351,131 → 36,351,132 | 1.000000000000000000 → 1.000566080061092436 |

February predates the sampled RHJ chain history. The RHJ Apple contract had no bytecode at the checked heights through the May payment window and did by August. The August Coinbase legacy multiplier was unchanged at the checked heights and its UI getter reverted. The February and May RHJ exclusions concern this Jersey deployment. [Deployment checks and reproduction](SOURCES.md#earlier-apple-source-checks) · [Rows and receipt hashes](../evidence/apple-followup/results.ndjson)

### Coinbase Apple pay-date update

The November 16 application was **four New York calendar days after November 12 ex-date**. Coinbase’s announcement and cash-action record identify the distribution, and the receipt and adjacent state verify the deployment update. [Action record and prospectus](SOURCES.md#coinbase) · [Block and transaction pins](#transaction-and-block-pins)

### September SPYx update

The October 31 change was **43 New York calendar days after SPY’s September 18 ex-date and one day after its October 30 payment**. Attribution to that distribution is inferred from size, the issuer’s Dividend label and proximity to October 30 payment. A separate +0.17496 bps update at October 30 23:55 UTC also carries the generic Dividend label. Its relation to this distribution is unknown. [Historical rows](../evidence/slice2/historical-results.ndjson) · [State Street distribution and source inventory](SOURCES.md#underlying-securities)

### Dividend denominator sensitivity

All comparisons below are in bps. Use gross cash `D` or conditional net cash `N` with the same denominator pair. **Cum** is the regular-session close `P` before the ex-date. **Ex** is the mechanical ex-adjusted reference `P − D`, which isolates the cash drop while holding the rest of the price fixed. It represents a scenario. The first ex-session trade and actual reinvestment price are unverified.

| Deployment | Gross cum / ex | Conditional net cum / ex | Residual vs cum-close / ex-adjusted scenario |
| --- | ---: | ---: | ---: |
| 02-09 AAPL xStocks | 9.34848 / 9.35723 | 6.54394 / 6.55006 | −0.30191 / −0.30803 |
| 02-09 AAPL Ondo | 9.34848 / 9.35723 | 6.54394 / 6.55006 | 0.01580 / 0.00968 |
| 05-11 AAPL xStocks | 9.20496 / 9.21344 | 6.44347 / 6.44941 | 0.00000 / −0.00594 |
| 05-11 AAPL Ondo | 9.20496 / 9.21344 | 6.44347 / 6.44941 | 0.01264 / 0.00671 |
| 08-10 AAPL xStocks | 8.61711 / 8.62454 | 6.03198 / 6.03718 | 0.00000 / −0.00520 |
| 08-10 AAPL Ondo | 8.61711 / 8.62454 | 6.03198 / 6.03718 | 0.00071 / −0.00449 |
| 08-10 AAPL RHJ | 8.61711 / 8.62454 | 6.03198 / 6.03718 | −0.37118 / −0.37638 |
| 09-18 SPY Ondo | — | — | — |
| 09-18 SPY xStocks | — | — | — |
| 11-12 AAPL xStocks | 7.59216 / 7.59793 | 5.31451 / 5.31855 | 0.00102 / −0.00302 |
| 11-12 AAPL Ondo | 7.59216 / 7.59793 | 5.31451 / 5.31855 | −0.01014 / −0.01418 |
| 11-12 AAPL Coinbase | 7.59216 / 7.59793 | 4.93490 / 4.93865 | 0.06899 / 0.06524 |
| 11-12 AAPL RHJ | 7.59216 / 7.59793 | 5.31451 / 5.31855 | −0.07211 / −0.07615 |
| 11-19 MSFT RHJ | 19.28033 / 19.31758 | 13.49623 / 13.52230 | −0.25968 / −0.28575 |
| 11-19 MSFT xStocks | 19.28033 / 19.31758 | 13.49623 / 13.52230 | 0.00000 / −0.02607 |
| 11-19 MSFT Ondo | 19.28033 / 19.31758 | 13.49623 / 13.52230 | −0.12254 / −0.14862 |
| 11-24 COST RHJ | 273.24644 / 280.92255 | 191.27251 / 196.64578 | 1.61416 / −3.75911 |
| 11-24 COST xStocks | 273.24644 / 280.92255 | 191.27251 / 196.64578 | 0.00000 / −5.37328 |
| 11-24 COST Ondo | 273.24644 / 280.92255 | 191.27251 / 196.64578 | 3.93793 / −1.43535 |

The conditional net scenarios use 70% of gross for Ondo U.S. company dividends and 65% for Coinbase Apple (30% withholding plus a 5% fee on gross, subject to treaty relief on withholding). RHJ Apple, Microsoft and Costco use 70% **before possible issuer costs** under the general withholding treatment described in their Final Terms. For the earlier Apple rows, these are scenario comparisons using published terms as a reference. Historical applicability and realized deductions are unverified. The xStocks dividend guide describes applicable withholding without specifying a numerical rate. The 30% xStocks assumption is illustrative. Actual event-level withholding, fees and reinvestment prices remain unknown. September SPY has no verified prior close, so both denominator scenarios are blank. The historical export’s illustrative stale feed mark implied 24.76032 bps gross.

**Ondo Costco’s 195.21044 bps sits between 191.27251 bps at the prior close and 196.64578 bps at the ex-adjusted reference.** A move from a +3.93793 bps residual to −1.43535 bps follows from changing the denominator alone. [Underlying price dates, issuer cash and deduction sources](SOURCES.md#dividend-reference-prices) · [Recompute the table](../scripts/dividend_scenarios.py)

#### xStocks equity dividend checks

The ledger already reported xStocks updates near 0.7× gross yield, including the August Apple transition. Four observations (May and August Apple, Microsoft and Costco) equal 70% of the prior-close gross yield at eight decimal places when computed from the unrounded close, and fall within **0.000000012 bps** of it when computed from the rounded published yields. [Ledger overlap](SOURCES.md#prior-art) · [Error bound](METHOD.md#timing-and-amount)

Each observed step is a whole number of 10⁻⁸ bps. The public gross yields are rounded to eight bps decimal places before the residual columns are calculated, so their last digits can differ from a calculation on the original closes. The **source-close column** computes 70% × 10,000 × cash ÷ close from the unrounded Nasdaq close (listed in `SOURCE_CLOSES` in `scripts/dividend_scenarios.py`) and rounds half-up to eight decimals. It equals the observed step for the four matches (May and August Apple, Microsoft, Costco) and differs for February and November Apple. **The "exactly 70% to eight decimals" statement holds only from these unrounded closes.** From the rounded published yields the same four rows differ in the ninth decimal, by up to 0.000000007 bps. A test asserts the equalities and inequalities. The mechanical ex-adjusted reference is farther from all six observations in absolute bps.

| Ex-date | Observed (bps) | Prior-close scenario (bps) | Source-close scenario, 8 dp (bps) | Residual vs prior close (bps) | Residual vs ex-adjusted (bps) | Price implied by 70% cash |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-02-09 AAPL | 6.24202685 | 6.543937869 | 6.54393787 | −0.301911015 | −0.308034328 | $291.57 |
| 2026-05-11 AAPL | 6.44347470 | 6.443474702 | 6.44347470 | −0.000000002 | −0.005936662 | $293.32 |
| 2026-08-10 AAPL | 6.03197906 | 6.031979065 | 6.03197906 | −0.000000005 | −0.005202312 | $313.33 |
| 2026-11-12 AAPL | 5.31552866 | 5.314512273 | 5.31451227 | +0.001016387 | −0.003021542 | $355.56 |
| 2026-11-19 MSFT | 13.49623247 | 13.496232463 | 13.49623247 | +0.000000007 | −0.026071444 | $508.29 |
| 2026-11-24 COST | 191.27250868 | 191.272508679 | 191.27250868 | +0.000000001 | −5.373276081 | $1097.91 |

The last column solves `P = 10,000 × 0.70 × D / observed_bps`. Holding the net fraction fixed makes the price identifiable in the scenario only. February Apple applied on its February 12 pay date. Its implied $291.57 reference exceeds both the prior close and the pay-date close. The pay-date close yields 6.95373 bps under the same assumption, 0.71170 bps above the observed change. November Apple’s implied reference is slightly below its prior close. Using its November 16 pay-date close increases the scenario to 5.35745 bps, 0.04192 bps above the observed change. [Dated close sources and recomputation](SOURCES.md#apple-close-corroboration)

#### Expanded 2026 xStocks equity check (13 events)

To test whether the 70% rule and prior-evening timing hold beyond the six core xStocks equity rows, we captured all seven additional pre-December 2026 xStocks equity dividends on the already-sampled Ethereum tokens (`MSFTx` Feb/May/Aug, `NVDAx` Mar/Jun/Sep, and `COSTx` Oct; `COSTx` had no earlier 2026 multiplier updates before October 30). Recompute this table with `python3 scripts/dividend_scenarios.py --expanded`. [Earlier 2026 rows](../evidence/earlier-2026/results.ndjson) · [Request pins](../evidence/rpc-requests.json)

Across all **13** 2026 xStocks equity dividends, **9 of 13** equalled 70% of prior-close gross yield to all eight decimal places from the unrounded Nasdaq closes. A clean regime split explains the four exceptions:

- **Q1 2026 (0 of 3 at 70%; all 3 on or after pay day):** February Apple (applied Feb 12 pay day, `−0.30191` bps), February Microsoft (applied Mar 12 pay day, `−6.88471` bps), and March Nvidia (applied Apr 2, one day after pay day, `−0.00618` bps).
- **May–November 2026 (9 of 10 at 70%; 10 of 10 on the prior trading-day evening):** all eight Tue–Fri ex-dates applied at 20:30:11 ET on the evening before ex-date (`ex_delta = −1`) and both Monday Apple ex-dates applied on the prior Friday evening (`ex_delta = −3`), every one arriving 11 seconds after scheduled UTC activation. Nine of ten matched 70% of prior-close gross yield to eight decimal places; November Apple (`+0.00102` bps) was the sole post-April exception.

| Ex-date | Observed (bps) | Prior-close scenario (bps) | Source-close scenario, 8 dp (bps) | Residual vs prior close (bps) | Residual vs ex-adjusted (bps) | Price implied by 70% cash |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026-02-09 AAPL | 6.24202685 | 6.543937869 | 6.54393787 | −0.301911015 | −0.308034328 | $291.57 |
| 2026-02-19 MSFT | 9.05623455 | 15.940940939 | 15.94094094 | −6.884706389 | −6.921091190 | $703.38 |
| 2026-03-11 NVDA | 0.37266506 | 0.378849380 | 0.37884938 | −0.006184321 | −0.006204826 | $187.84 |
| 2026-05-11 AAPL | 6.44347470 | 6.443474702 | 6.44347470 | −0.000000002 | −0.005936662 | $293.32 |
| 2026-05-21 MSFT | 15.12848525 | 15.128485253 | 15.12848525 | −0.000000003 | −0.032766685 | $421.06 |
| 2026-06-04 NVDA | 8.14901048 | 8.149010478 | 8.14901048 | +0.000000002 | −0.009497679 | $214.75 |
| 2026-08-10 AAPL | 6.03197906 | 6.031979065 | 6.03197906 | −0.000000005 | −0.005202312 | $313.33 |
| 2026-08-20 MSFT | 13.15273275 | 13.152732754 | 13.15273275 | −0.000000004 | −0.024760010 | $484.31 |
| 2026-09-10 NVDA | 7.82402647 | 7.824026469 | 7.82402647 | +0.000000001 | −0.008754840 | $223.67 |
| 2026-10-30 COST | 10.33049554 | 10.330495546 | 10.33049554 | −0.000000006 | −0.015268130 | $996.08 |
| 2026-11-12 AAPL | 5.31552866 | 5.314512273 | 5.31451227 | +0.001016387 | −0.003021542 | $355.56 |
| 2026-11-19 MSFT | 13.49623247 | 13.496232463 | 13.49623247 | +0.000000007 | −0.026071444 | $508.29 |
| 2026-11-24 COST | 191.27250868 | 191.272508679 | 191.27250868 | +0.000000001 | −5.373276081 | $1097.91 |

| Earlier-2026 event | First changed block ET | Ex / pay days | Adjacent blocks | Observed bps |
| --- | --- | ---: | --- | ---: |
| MSFT Feb 19 (`MSFTx`) | Mar 12 19:55:11 EDT | +21 / 0 | 24,644,795 → 24,644,796 | 9.05623 |
| NVDA Mar 11 (`NVDAx`) | Apr 2 07:20:11 EDT | +22 / +1 | 24,791,584 → 24,791,585 | 0.37267 |
| MSFT May 21 (`MSFTx`) | May 20 20:30:11 EDT | −1 / −22 | 25,140,042 → 25,140,043 | 15.12849 |
| NVDA Jun 4 (`NVDAx`) | Jun 3 20:30:11 EDT | −1 / −23 | 25,240,452 → 25,240,453 | 8.14901 |
| MSFT Aug 20 (`MSFTx`) | Aug 19 20:30:11 EDT | −1 / −22 | 25,792,751 → 25,792,752 | 13.15273 |
| NVDA Sep 10 (`NVDAx`) | Sep 9 20:30:11 EDT | −1 / −22 | 25,943,410 → 25,943,411 | 7.82403 |
| COST Oct 30 (`COSTx`) | Oct 29 20:30:11 EDT | −1 / −15 | 26,301,991 → 26,301,992 | 10.33050 |

### November Apple close sensitivity

As a separate timing sensitivity for Ondo and Coinbase, use the November 16 pay-date close against their stated-rate scenarios. That close became available after Coinbase’s update.

| Deployment | Observed bps | Residual vs Nov 11 cum-close | Residual vs Nov 16 pay close | Price implied by stated-rate cash and observed bps |
| --- | ---: | ---: | ---: | --- |
| Ondo BNB | 5.30437 | −0.01014 | −0.05308 | $356.31, above the Nov 11 high |
| Coinbase Base | 5.00389 | +0.06899 | +0.02912 | $350.73, below the Nov 16 low |

Neither close establishes the issuer’s reinvestment price or event-level deductions. The historical Coinbase export uses the pay-date close for its reported comparator. [Nasdaq close dates and terms](SOURCES.md#dividend-reference-prices)

## Ondo total-return price path

Holding the sampled SPY 24/5 underlying quote fixed, the Ethereum multiplier update raised the formula value from **$768.73702430** to **$770.07365658 per raw SPYon**. The calculated and issuer API rounds held their prior values through the 30-minute follow-up. The rounds were 11h 56m 12s and 11h 38m 48s old, respectively, at activation. A third SPYon proxy, the 24/7 feed, returned empty data at these heights.

The current Chainlink directory lists a **24-hour heartbeat** and **0.5% deviation threshold** on each of those SPYon proxies. The observed round ages were inside that heartbeat and the isolated 17.38738 bps multiplier move was below the 50 bps threshold. These observations give no evidence of a missed update trigger. Historical configurations, other market moves, live issuer fills and the first subsequent reprice remain unverified. [Chainlink directory pins inventory](SOURCES.md#original-evidence-inventory) · [Feed methodology](https://docs.chain.link/data-feeds/tokenized-equity-feeds/ondo) · [Pinned rounds](../evidence/slice2/historical-results.ndjson)

## November RHJ ex-date checks

See the [MSFT and COST denominator scenarios](#dividend-denominator-sensitivity) for the cross-product comparisons. Mainnet RPC returned the RHJ filtered logs, receipts and headers. Pinax returned exact-height multiplier calls. RHJ and underlying notices support attribution without dividend IDs in the logs. Ondo attribution uses the underlying notices, the timing and the magnitudes of asset-indexed oracle updates. COSTon’s successful receipt is `0x90ca11d0bbb3d46cb85b0e89d741e72cbc2a94b1a64a6261780b0768ab95004c` in block 135,371,960. COSTx block 26,481,731 and SPYx block 26,313,127 use issuer history and adjacent state. [Cutoff results and pins](../evidence/repair/december-cutoff.ndjson) · [Original evidence inventory](SOURCES.md#original-evidence-inventory)

## December interim capture

Measured on December 22, 2026 between 13:08 and 13:29 UTC, before NVIDIA's December 23 payment date. Each saved snapshot replays to the same rows. The headline findings above keep their November 26 cutoff. [Interim rows](../evidence/december-interim/results.ndjson)

| Row | Status | Applied (ET) | Observed bps | Windows still open or unread |
| --- | --- | --- | ---: | --- |
| NVDA RHJ | Measured | Dec 1 20:15:54 | 11.05915 | Payment window, through Dec 26 00:00 ET |
| NVDA xStocks | Unattributed candidate | Dec 1 20:30:11 | 11.16998 | Payment window, through Dec 26 00:00 ET |
| NVDA Ondo BNB | Unresolved | — | — | Ex-date window unread, thirdweb HTTP 429 |
| NVDA Coinbase | Unresolved | — | — | Ex-date read separately (below). Payment window open |
| SPY Ondo Ethereum | Unattributed candidate | Dec 17 20:05:59 | 22.90281 | None |
| SPY RHJ | Unattributed candidate | Dec 17 20:15:44 | 22.62978 | Payment window, Jan 28 to Feb 1, 2027 |
| SPY xStocks | Window open | — | — | No change in the ex-date window. Payment window, Jan 28 to Feb 1, 2027 |
| COST RHJ | Measured, unchanged | Nov 23 20:15:50 | 192.88667 | None. No further change in the Dec 3 to Dec 7 payment window |
| COST Ondo BNB | Measured, unchanged | Nov 23 20:06:02 | 195.21044 | None |
| COST xStocks | Measured, unchanged | Nov 23 20:30:11 | 191.27251 | Payment window unread, HTTP 429 |
| MSFT RHJ | Measured, unchanged | Nov 18 20:15:47 | 13.23655 | None. No further change in the Dec 9 to Dec 13 payment window |
| MSFT Ondo BNB | Measured, unchanged | Nov 18 20:05:52 | 13.37369 | None |
| MSFT xStocks | Measured, unchanged | Nov 18 20:30:11 | 13.49623 | Payment window unread, HTTP 429 |
| MSFT Coinbase | Unresolved | — | — | Payment window unread. PublicNode returned HTTP 403 and thirdweb HTTP 429 |

- **One new measured row.** NVDA RHJ applied on the evening before the December 2 ex-date and 22 calendar days before the December 23 process date. RHJ's action record lists the $0.25 rate and that date.
- **Candidates stay unattributed.** The timing of the NVDA xStocks and SPY changes fits the November pattern. The configuration holds no issuer or notice attribution for them, so they are not counted as measurements.
- **NVDA Coinbase, ex-date window only.** A separate PublicNode read returned the same multiplier (1.000537939576369481) at November 29 13:01:24 and December 4 09:00:00 UTC and no multiplier logs between those blocks. The full capture did not complete, so the row stays unresolved. [Read](../evidence/december-interim/nvda-coinbase-ex-window.json)
- **SPY amount.** The [State Street workbook](https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx) read on December 22 lists $2.336525 per unit, ex-date December 18, payable January 29, 2027.
- **No yield comparison.** Nasdaq price requests timed out, so these rows carry no gross-yield or withholding comparison.

## Manual December queue

The 14 queued deployment rows yielded six measured November transitions, one open row (MSFTc, elapsed ex-date search empty and payment window pending) and seven future rows at the cutoff. The December 22 state of the queue is in the [interim capture](#december-interim-capture). Recheck each search window as time passes. A measured ex-date row can coexist with a future payment window. [All target keys](../evidence/slice2/december-queue.ndjson) · [Manual capture command](../HANDOFF.md#december-manual-rerun)
