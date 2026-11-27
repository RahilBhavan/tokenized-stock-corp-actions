# Slice 1 results

**Retain all four product lines on the sampled public deployments.** The same Apple dividend is observable in contract state for Ethereum AAPLx, Ondo's BNB Chain AAPLon oracle, Base AAPLc and Robinhood Chain RHJ AAPL. Ondo's Ethereum oracle also replays a separate SPYon update. Drop Robinhood Classic from the cash-dividend multiplier comparison. Leave Ondo AAPLon on Ethereum unresolved on the sampled oracle. Evidence cutoff 2026-11-26. [Method](METHOD.md) · [Sources](SOURCES.md)

## Underlying events

- **Apple** declared $0.27 per common share on November 2, 2026, payable November 16 to November 12 record holders. Nasdaq explicitly lists November 12 as the ex-date. [Apple release](https://www.apple.com/newsroom/2026/11/apple-reports-fourth-quarter-results/) · [Pinned Nasdaq row inventory](SOURCES.md#original-evidence-inventory)
- **SPY** had a U.S. distribution of $1.888834 per unit, ex and record September 18, 2026, payable October 30, 2026. Use State Street's U.S. listing date for this sample. [Pinned State Street row inventory](SOURCES.md#original-evidence-inventory)

## Observed values

Dates and times in this table are UTC. Values are exact 18-decimal integers divided by 10¹⁸. The bps column is the observed change relative to the prior multiplier.

| Verdict and sample | Prior → effective value | Observed change | Adjacent blocks before → after | First block with new value |
| --- | --- | ---: | --- | --- |
| Retain xStocks Ethereum AAPLx | 1.003269012539818700 → 1.003802303058803200 | +5.31552866 bps | 26,395,581 → 26,395,582 | 2026-11-12 01:30:11 |
| Retain Ondo BNB Chain AAPLon oracle | 1.003376073740221058 → 1.003908301513611930 | +5.30436979 bps | 133,069,296 → 133,069,297 | 2026-11-12 01:06:14 |
| Retain Coinbase Base AAPLc | 1.000000000000000000 → 1.000500389301980219 | +5.00389302 bps | 58,271,536 → 58,271,537 | 2026-11-16 15:58:03 |
| Retain Robinhood Chain RHJ AAPL | 1.000566080061092436 → 1.001090616965388660 | +5.24240142 bps | 112,179,386 → 112,179,387 | 2026-11-12 02:13:20 |
| Retain Ondo Ethereum SPYon oracle | 1.007720910150127119 → 1.009473072784042724 | +17.38737994 bps | 26,000,684 → 26,000,685 | 2026-09-18 00:06:59 |

[Exact requests](../evidence/rpc-requests.json) · [Original RPC inventory](SOURCES.md#original-evidence-inventory)

## Timing and attribution

- **xStocks.** The issuer's keyless history labels the update a dividend and gives activation at November 12 01:30:00 UTC. The schedule transaction in block 26,394,410 was mined November 11 21:35:23 UTC. The first block with the new value arrived 11 seconds after scheduled activation. On the New York clock that activation was November 11 at 20:30 EST, on the evening before the ex-date. Applying the current developer guide's generic 00:30 UTC the day after the ex-date literally to November 12 would give November 13 00:30 UTC, 23 hours later than the case-specific schedule. The guide and historical action differ for this sample. Effective historical policy is unverified. The sources reviewed specify applicable withholding without establishing an AAPLx numerical rate for this event. [History inventory](SOURCES.md#original-evidence-inventory) · [Developer guide](https://docs.xstocks.fi/developers/multipliers)
- **Ondo.** AAPLon's BNB Chain event indexes the issuer-listed Apple token and the observed jump lands at 20:06:14 EST on November 11. The Ethereum SPYon update lands at 20:06:59 EDT on September 17. Both are about seven minutes into the relevant ex-date overnight session under Ondo's 20:00 ET convention. Amount, timing, and direction support dividend attribution. Neither log carries a dividend ID and no issuer event-level reconciliation record was available in the keyless evidence for these two updates. Ondo's stated 30% withholding for U.S. company dividends implies $0.189 per Apple share before any other adjustment. [Corporate actions](https://docs.ondo.finance/ondo-stocks/corporate-actions.md) · [Ondo fees and taxes](https://docs.ondo.finance/ondo-stocks/fees-and-taxes.md)
- **Coinbase.** The pre-announcement was recorded November 12 01:36:05 UTC in block 56,284,948. A legacy and an ERC-8056 log co-emit when the multiplier changes in the November 16 payment-date transaction. Coinbase's action record names a cash dividend and supplies the same announcement and applied timestamps. A historical read at block 56,688,121, the last UTC block on the ex-date, still returns 1.0. The Apple CB Certificates prospectus states 30% withholding, subject to treaty relief, and a 5% distribution fee on gross. Under those stated rates, $0.27 × (1 − 0.30 − 0.05) gives $0.1755 per underlying share. The actual reinvestment execution price and event-level deductions were not verified. [Action record inventory](SOURCES.md#original-evidence-inventory) · [Apple CB Certificates prospectus](https://api.coinbase.com/v1/tokenized-stocks/prospectus/AAPLc.pdf)
- **Robinhood RHJ.** The multiplier was scheduled at November 12 02:03:51 UTC, effective at 02:13:20 UTC, or November 11 at 21:13:20 EST. The issuer's action record labels a completed $0.27 cash dividend and gives a November 16 `processDate`. Keep that API date distinct from the onchain effective timestamp. The API defines `processDate` as a scheduling date and identifies it as the multiplier-effective date for splits. The AAPL Final Terms describe the benefit net of applicable issuer costs and generally 30% withholding on dividend equivalents under section 871(m). The event's realized deduction was not verified. [Issuer action row inventory](SOURCES.md#original-evidence-inventory) · [API schema](https://docs.robinhood.com/chain/stock-token-apis/) · [RHJ AAPL Final Terms](https://cdn.robinhood.com/assets/robinhood/legal/rhj_final_terms_for_tokenised_debt_securities_linked_to_apple.pdf)
- **Robinhood Classic.** The 10-Q distinguishes the June 2025 bilateral Classic product from the July 2026 tokenized debt product. Classic documents cash dividends paid in euros in account history and account position adjustments for splits. The customer terms also refer to burning on close, and the legal risk disclosure describes split rebases. The evidence does not expose a comparable public ex-dividend multiplier for Classic's customer cash credit. **Drop Classic cash dividends** from the audit and leave Classic split deployment and replay unverified. [10-Q](https://investors.robinhood.com/static-files/466e36e8-49f5-42be-ba40-e32c0e3fff7c) · [Classic dividend handling](https://robinhood.com/eu/en/support/articles/corporate-actions-for-stock-tokens/)
- **Ondo Ethereum AAPLon.** The same historical `getSValue(address)` call with this deployment's token as the key reverted `0x470cbf47` at blocks 26,395,134 and 26,431,040. The same oracle demonstrably supports SPYon. The issuer multiplier API returned HTTP 403 without a key, and the Chainlink documents establish an oracle mechanism rather than asset coverage for AAPLon on Ethereum. **Unresolved** for that chain/asset pairing. BNB Chain provides the public historical Apple sample. [RPC evidence inventory](SOURCES.md#original-evidence-inventory) · [API failure inventory](SOURCES.md#original-evidence-inventory)

## Transaction and block pins

| Sample | Announcement/update transaction and block | Effective block hash |
| --- | --- | --- |
| xStocks AAPLx | `0x11d0fbf020ebde6b926889becf4222c684e30908f11b85be397c80ea3f47f999` at 26,394,410 | `0x4e50551688ee63c4f6568f3944dad93d1b5540f3a7b851458ab203f1e6830af6` |
| Ondo BNB Chain AAPLon | `0xf6555b86e5a9cbcd4e53b43aa1d61a76d794a96a4375de4d29559d0d2a0bb9f8` at 133,069,297 | `0xcb7c3609b40d580a21d26a8203912eef960819da8f1ece19558988f2eac5723e` |
| Coinbase AAPLc | `0x194cf3f65e657060df3425c76cf9b03c5cc19ca0c2afe647e4f882c18c50de40` at 58,271,537 | `0x5d5921b8799c53c67a888bd28b7f90a56790e4d97db9aa9d4bef903d40afaeb0` |
| Robinhood RHJ AAPL | `0x0992a1817b01f5721f2e020e877cb8a9345849aa5c3c1090e273b7dd477cf337` at 112,173,984 | `0x85778b755669260a52ce0967e9bd866dfd33610ea80e1e05e116ddfba3d42bd8` |
| Ondo Ethereum SPYon | `0x3a715f60f4ba767c0a522c77575c541a4b9f30bc7820145c2b687d6db87c8a21` at 26,000,685 | `0x775f40bf78d31907ad2d661c1e2b54467faf3563800dc653aeb8320043c50433` |

The keyless kill test establishes public historical observability. The bps are multiplier changes. A reinvestment accuracy verdict, split coverage and December measurements require further evidence.

# Slice 2 results · historical cutoff 2026-11-26

**Six of seven split observations matched the declared ratios exactly.** All seven changed on the split-adjusted calendar date in New York, from 9h 30m before to 3h 38m 09s after the regular-session open. Both Ondo BNB samples were flagged paused before application. For November Apple, stated-deduction cash scenarios differ from observed changes by −0.01014 bps for Ondo and +0.02912 bps for Coinbase at their respective selected closes. Using the other close raises both absolute differences.

The historical replay has 16 deployment observations across seven underlying events at the November 26, 19:59 UTC cutoff. The separate November follow-up adds six observed deployment rows across MSFT and COST. Both sets are purposive. [Historical results NDJSON](../evidence/slice2/historical-results.ndjson) · [Method](METHOD.md#slice-2-event-audit)

![Six of seven split observations matched exactly. Applying the splits ranged from 9h 30m before to 3h 38m 09s after the 09:30 ET regular-session open. The two Ondo BNB rows applied after that open, with the oracle flag paused before application. SOXXon was 125 wei short of 3×. Apple changes of about 5 bps differed from selected net-close scenarios by −0.01014 and +0.02912 bps.](summary.png)

## Splits

All seven first changed blocks fall on the ex-date in New York. The 09:30 ET anchor is the regular-session open. Listed underlyings may trade in earlier sessions. [Nasdaq sessions](https://listingcenter.nasdaq.com/rulebook/nasdaq/rules/Nasdaq%20Equity%201)

| Underlying event | Deployment | Declared ratio | Exact integer match | First changed block ET | From 09:30 ET | Checked against |
| --- | --- | ---: | --- | --- | ---: | --- |
| SOXX Nov 5 | xStocks Ethereum | 3:1 | Yes | 09:00:11 EST | −29m 49s | +11s from issuer record and contract schedule |
| SOXX Nov 5 | RHJ Robinhood Chain | 3:1 | Yes | 09:30:00 EST | 0s | Published split date met, contract stamp matched |
| SOXX Nov 5 | Ondo BNB Chain | 3:1 | 125 wei short | 13:08:09 EST | +3h 38m 09s | No documented split deadline on this surface |
| SNDK Nov 20 | Coinbase Base | 8:1 | Yes | 00:00:00 EST | −9h 30m | Applied timestamp in issuer record and contract stamp matched |
| SNDK Nov 20 | xStocks Ethereum | 8:1 | Yes | 04:30:11 EST | −4h 59m 49s | +11s from issuer record and contract schedule |
| SNDK Nov 20 | RHJ Robinhood Chain | 8:1 | Yes | 09:30:00 EST | 0s | Published split date met, contract stamp matched |
| SNDK Nov 20 | Ondo BNB Chain | 8:1 | Yes | 11:44:25 EST | +2h 14m 25s | No documented split deadline on this surface |

SOXXon moved from **1,000,787,897,698,614,475** to **3,002,363,693,095,843,300** wei. Exactly 3× is **3,002,363,693,095,843,425**, so the signed bps residual is about **−1.2490 × 10⁻¹² bps**. It displays as 20,000.00000000 bps observed at eight decimal places. SNDKon moved from exactly 10¹⁸ to 8 × 10¹⁸ wei, or exactly +70,000 bps. The six exact matches have zero signed error. RHJ SOXX has three logged candidates. Two reconcile to one transition, while the intervening proposed value fails the state check. [Historical replay](../evidence/slice2/historical-results.ndjson)

Both BNB receipts have status 1 and include the asset-indexed `CorporateActionApplied` emitted by `0xF4Fd8a1B412633e10527454137A29Db7Aa35F15e`. For each asset the archived flag flips 0→1 at the prior evening’s 20:00 EST boundary below, is 1 just before application and returns to 0 in the application block. This is evidence of an oracle halt at the sampled boundaries. Venue availability and fills were outside the observation. [Headers, calls, log queries and receipts inventory](SOURCES.md#original-evidence-inventory)

| BNB asset | Pause start (UTC) and block | Previous → applied block |
| --- | --- | --- |
| SOXXon | Nov 5 01:00:00 · 131,725,049 | 131,862,087 → 131,862,088 |
| SNDKon | Nov 20 01:00:00 · 134,603,491 | 134,729,357 → 134,729,358 |

- **SOXXon** receipt `0x06094df101fde6dd46d9ad28d6461611780219a812a124d91a9d0aec21b945e4`. Previous and applied block hashes `0xea27a8178c168e5712cb1b3c8ddea2f7b573ed88c99f3096eb34a980d7ee0fb1` → `0xca12ebbe866387ffa7e1d8aadd210caa882f7c594141f148dc1efa70831fbf97`.
- **SNDKon** receipt `0xf4035bb84788500839e8d1ade0b07ad384e8ee3a9a839cd9e6c266dacffc6aa0`. Previous and applied block hashes `0x3b138c92756292aeade9a9300f89fb51a72c44ef5d1199e3dc46f3ec769feea2` → `0x925416034726e4f28251890339f9b38ca66757e61b6b1810f35a88132cda55df`.

## Dividends

All observed changes are bps versus prior state. Ex/pay offsets are whole New York calendar days. The dated references in the final column distinguish published rules, retrospective records and contract stamps.

| Ex-date | Deployment | Gross USD/share | Observed bps | First changed block ET | Ex/pay offsets | Timing compared with the available reference |
| --- | --- | ---: | ---: | --- | ---: | --- |
| AAPL Feb 9 | xStocks Ethereum | 0.26 | 6.24203 | Feb 12 18:55:11 EST | +3 / 0 | Pay day, +11s from issuer history |
| AAPL May 11 | xStocks Ethereum | 0.27 | 6.44347 | May 8 22:30:11 EDT | −3 / −6 | Prior Friday, +11s from issuer history |
| AAPL Aug 10 | xStocks Ethereum | 0.27 | 6.03198 | Aug 7 20:30:11 EDT | −3 / −6 | Prior Friday, +11s from issuer history |
| SPY Sep 18 | Ondo Ethereum | 1.888834 | 17.38738 | Sep 17 20:06:59 EDT | −1 / −43 | Inside documented possible halt window, subject to ETF exceptions |
| SPY Sep 18 | xStocks Ethereum | 1.888834 | 17.32042 | Oct 31 09:45:11 EDT | +43 / +1 | +11s from issuer history, September attribution inferred |
| AAPL Nov 12 | xStocks Ethereum | 0.27 | 5.31553 | Nov 11 20:30:11 EST | −1 / −5 | +11s from contract stamp, scheduled 23h earlier than current generic guide |
| AAPL Nov 12 | Ondo BNB Chain | 0.27 | 5.30437 | Nov 11 20:06:14 EST | −1 / −5 | Inside documented possible halt window |
| AAPL Nov 12 | Coinbase Base | 0.27 | 5.00389 | Nov 16 10:58:03 EST | +4 / 0 | Pay day, issuer action and applied block agree |
| AAPL Nov 12 | RHJ Robinhood Chain | 0.27 | 5.24240 | Nov 11 21:13:20 EST | −1 / −5 | Contract stamp matched. Nov 16 API process date is a cash scheduling field |

The generic xStocks dividend guide’s 00:30 UTC on the day after ex-date differs from all four AAPL activations. Historical applicability of the current guide is unknown. The first-block search brackets each scheduled timestamp, so an 11-second gap measures block granularity and proximity to that record. Earlier AAPL rows and September SPYx use verified adjacent state and issuer activation, with receipt fields absent. SPYx’s larger Oct 31 change is attributed to the September distribution by size, the issuer’s Dividend label and proximity to Oct 30 payment. Issuer history also has a separate +0.17496 bps update at Oct 30 23:55 UTC with the same general label. Its relation to the distribution is unknown. [Historical NDJSON](../evidence/slice2/historical-results.ndjson) · [Issuer history and SPYx adjacent state inventory](SOURCES.md#original-evidence-inventory)

### November Apple close sensitivity

The scenarios use the November 11 pre-ex-date close and November 16 pay-date close. At the stated rates, net cash in the comparison is $0.189 for Ondo (30% withholding) and $0.1755 for Coinbase (30% withholding plus 5% fee on gross). The November 16 close became available after the Coinbase update.

| Deployment | Observed bps | Residual vs Nov 11 close | Residual vs Nov 16 close | Price implied by stated-rate cash and observed bps |
| --- | ---: | ---: | ---: | ---: |
| Ondo BNB | 5.30437 | **−0.01014** | −0.05308 | $356.31, above the Nov 11 high |
| Coinbase Base | 5.00389 | +0.06899 | **+0.02912** | $350.73, below the Nov 16 low |

Bold cells are the reported scenarios. The close and day-range checks leave both actual reinvestment prices and event-level deductions unknown. RHJ Apple’s 30%-only scenario is 5.31451 bps before possible issuer costs. The report stores the gross and net comparator fields separately. Historical September SPY gross-yield comparisons use an illustrative stale underlying feed mark. [Nasdaq rows inventory](SOURCES.md#original-evidence-inventory) · [Offering terms](SOURCES.md)

## Ondo total-return price path

Holding the sampled SPY 24/5 underlying quote fixed, the Ethereum multiplier update raised the formula value from **$768.73702430** to **$770.07365658 per raw SPYon**. The calculated and issuer API rounds held their prior values through the 30-minute follow-up. The rounds were 11h 56m 12s and 11h 38m 48s old, respectively, at activation. A third SPYon proxy, the 24/7 feed, returned empty data at these heights.

The current Chainlink directory lists a **24-hour heartbeat** and **0.5% deviation threshold** on each of those SPYon proxies. The observed round ages were inside that heartbeat and the isolated 17.38738 bps multiplier move was below the 50 bps threshold. These observations give no evidence of a missed update trigger. Historical configurations, other market moves, live issuer fills and the first subsequent reprice remain unverified. [Chainlink directory pins inventory](SOURCES.md#original-evidence-inventory) · [Feed methodology](https://docs.chain.link/data-feeds/tokenized-equity-feeds/ondo) · [Pinned rounds](../evidence/slice2/historical-results.ndjson)

## November RHJ ex-date checks

The current producer captured both RHJ changes live using the full elapsed ex-date windows. Mainnet RPC returned the filtered log, receipt and block headers. Pinax returned exact-height multiplier calls. Matching RHJ and underlying notices support attribution, with no dividend ID in these logs. The same cutoff capture includes MSFTx, COSTx and the two BNB Ondo rows.

| Ex-date | Deployment | Gross USD/share | Observed bps | Conditional net bps / error | First changed block ET | Ex/pay offsets | Timing reference |
| --- | --- | ---: | ---: | ---: | --- | ---: | --- |
| MSFT Nov 19 | Ondo BNB | 0.98 | 13.37369 | 13.49623 / −0.12254 | Nov 18 20:05:52 EST | −1 / −22 | Inside documented possible halt window |
| MSFT Nov 19 | RHJ Robinhood Chain | 0.98 | 13.23655 | unknown | Nov 18 20:15:47 EST | −1 / −22 | Contract stamp met, Dec 10 cash process date |
| MSFT Nov 19 | xStocks Ethereum | 0.98 | 13.49623 | unknown | Nov 18 20:30:11 EST | −1 / −22 | +11s from issuer history |
| COST Nov 24 | Ondo BNB | 30.00 | 195.21044 | 191.27251 / +3.93793 | Nov 23 20:06:02 EST | −1 / −11 | Inside documented possible halt window |
| COST Nov 24 | RHJ Robinhood Chain | 30.00 | 192.88667 | unknown | Nov 23 20:15:50 EST | −1 / −11 | Contract stamp met, Dec 4 cash process date |
| COST Nov 24 | xStocks Ethereum | 30.00 | 191.27251 | unknown | Nov 23 20:30:11 EST | −1 / −11 | +11s from issuer history |

The prior closes implied gross comparators of **19.28033 bps** for MSFT and **273.24644 bps** for COST. The xStocks values match a hypothetical 30%-withholding scenario to the displayed precision. Applicable event-level xStocks deductions remain unknown. Ondo attribution uses the independently dated underlying notice, the expected overnight timing and the size of the change. This is inference from the oracle update. COSTon’s successful receipt is `0x90ca11d0bbb3d46cb85b0e89d741e72cbc2a94b1a64a6261780b0768ab95004c` at block 135,371,960. COSTx block 26,481,731 uses issuer history and adjacent state. SPYx block 26,313,127 has the same proof type. [Cutoff results and complete pins](../evidence/repair/december-cutoff.ndjson) · [SPYx state pins inventory](SOURCES.md#original-evidence-inventory)

## Manual December queue

The 14 queued deployment rows yielded six measured November transitions, one open row (MSFTc, elapsed ex-date search empty and payment window pending) and seven future rows at the cutoff. The sponsor’s December SPY amount and all December applications are pending. Recheck each search window as time passes. A measured ex-date row can coexist with a future payment window. [All target keys](../evidence/slice2/december-queue.ndjson) · [Manual capture command](../README.md#december-manual-rerun)
