# Corporate-action audit method

## Observability test

Cutoff 2026-11-26. The observability test asks whether a keyless reader can recover the deployed adjustment for a real historical dividend. The sample is Apple's November cash dividend across the four product lines, with one additional Ethereum Ondo sample using State Street's September SPY distribution. [Source register](SOURCES.md)

### Classification

- **Retain** when issuer identity, a historical onchain state change and its update log can be reproduced by keyless reads. Retention applies to the sampled contract and chain.
- **Drop** a product surface when its documented cash adjustment is only observable in a customer account and there is no comparable public multiplier or total-return adjustment in the evidence.
- **Unresolved** where there is a documented mechanism but the attempted deployment, asset key or endpoint fails to yield a historical update. An infrastructure error or an empty log search alone cannot establish absence.

Keep five layers separate in the audit. The issuer describes the product mechanism. Offering terms specify treatment of dividends, deductions and legal exposure. Arithmetic compares integer multiplier values. Onchain state and logs fix the observed value and time. Attribution and policy comparisons are interpretations, with stronger support where an issuer action record also names the dividend.

### Contracts and reads

| Product and network | Issuer-identified asset | Historical read and adjustment |
| --- | --- | --- |
| xStocks Ethereum, chain 1 | AAPLx `0x9d275685dC284C8eB1C79f6ABA7a63Dc75ec890a` | `getCurrentMultiplier()` `0x2b63c300` returns multiplier, periods passed and nonce. `multiplier()` `0x1b3ed722`, `newMultiplier()` `0x60638067` and `newMultiplierActivationTime()` `0x5416d876` corroborate the scheduled rebase. |
| Ondo BNB Chain, chain 56 | AAPLon `0x390a684EF9cADE28A7AD0DFa61AB1Eb3842618c4` | `getSValue(address)` `0x0a562827` on `SyntheticSharesOracle` `0xF4Fd8a1B412633e10527454137A29Db7Aa35F15e`, with the AAPLon address ABI-padded as the argument. Returns shares per raw token and a pause flag. |
| Ondo Ethereum, chain 1 | SPYon `0xFeDC5f4a6c38211c1338aa411018DFAf26612c08`; AAPLon `0x14c3abF95Cb9C93a8b82C1CdCB76D72Cb87b2d4c` | The `getSValue(address)` target is `0x9BC39DB6fbB44B91a48b8D5A6C208B82B1741bE6`. SPYon returns both fields. AAPLon reverts with `AssetNotFound()` `0x470cbf47` on this oracle at both tested dates. |
| Coinbase Base, chain 8453 | AAPLc `0xb200000000000000000000C2e324d24d7eEcd1fb` | B20 `uiMultiplier()` `0xa60bf13d`; legacy `multiplier()` `0x1b3ed722`. These represent shares per raw ERC-20 token. |
| Robinhood Chain, chain 4663 | RHJ AAPL `0xaF3D76f1834A1d425780943C99Ea8A608f8a93f9` | ERC-8056 `uiMultiplier()` `0xa60bf13d`, `newUIMultiplier()` `0xdc767007`, `effectiveAt()` `0x97a4064f`. The raw ERC-20 balance is unscaled. |

xStocks issuer documentation says Ethereum contract balances are already scaled. The historical EIP-1967 implementation slot identifies `0x65c40D624Af3B18C109fBF87B7DEff34CdC5f19b`. Ondo's Ethereum GMToken proxy has a beacon at `0x985462c9aa4d6c3ad59ae6e1e9c0c11347ed1598` and the historical beacon resolves to `0xebBcb2cEE51c2FeE4062c9C1270dcb98B0b22250`. The adjustment is in the separate oracle. Chainlink documents a total-return price of underlying equity price × `sValue`. Ondo also documents scaled display on BNB Chain and Solana. The historical check measures the onchain oracle input, with the pause flag observed false on both sides. Chainlink round values, the issuer's mint/redeem quotes, venue fills and wallet display parity are outside the initial test. [Source register](SOURCES.md)

| Event signature | Keccak-256 topic 0 | Sample use |
| --- | --- | --- |
| `MultiplierScheduled(uint256,uint256)` | `0x0fc82f15d800f52869be69bb6dec5615511ff09b246f46c6fe20618c2a845d20` | xStocks scheduled multiplier and activation Unix time |
| `SValueUpdated(address,uint256,uint256)` | `0xacf4cb25f16a3eeea932371aa43e3d44041d4f249c3287ffdb738ad9b7a79d8b` | Ondo indexed asset address in topic 1 and old/new `sValue` in data |
| `CorporateActionApplied(address,uint128,uint128)` | `0x099d73d6bfcc30d71c018b07224ab40835e5c15e321557a07c4fe2c272e87777` | Ondo indexed asset and old/new `sValue`; archived pause boundary checked separately |
| `UIMultiplierUpdated(uint256,uint256,uint256)` | `0x2205df4534432b2f60654a3fdb48737ffdaf3e9edb1a498bd985bc026b15b055` | Coinbase and RHJ old/new multiplier and effective Unix time |
| `MultiplierUpdated(uint256)` | `0x4dbe4840d7465bd162f67814cea0b519567a2e0e578bcde61e7f4ced361e5a3d` | Coinbase legacy co-emission in the same update receipt |
| `Announcement(address,string,string,string)` | `0xccebf8218a62875909564adef86a6f4df81503cb617221e793357d62f8e813f7` | Coinbase indexed sender and notice ID, description and URI in data |

### Reproduce the observations

Use the [clean checkout commands](../README.md#run-it) for arithmetic and fresh exact-height checks. The [request recipe](../evidence/rpc-requests.json) gives the public methods, calldata, height tags and receipt IDs for measured observations. Full receipt, call and explorer captures stay in the authorized local cache. The [source register](SOURCES.md#fetch-and-replay) explains how to materialize it for exact offline replay.

Confirm adjacent block numbers, parent linkage and change in state. For scheduled adjustments, check the timestamp threshold against the prior and effective block. For the immediate Ondo updates, match the receipt block hash to the new state block. Reconcile the log emitter, topic, indexed asset where applicable, and values with the adjacent state. Read the legacy and ERC-8056 Coinbase co-emission as one change. Treat all multipliers as 18-decimal integers. Compute observed change in bps as `10,000 × (new − old) / old` before rounding for presentation.

Identifying actual dividend amounts requires a product-specific reinvestment price, applicable withholding and distribution fees. A simple dividend benchmark with those inputs is `10,000 × net dividend per underlying share / reinvestment price per underlying share`. Report timing against an explicit convention, separating UTC, the New York calendar day, the overnight session and payment date. For splits use the stated split ratio and the declared market-effective date. Ordinary market price movement, issuer reference-price choices and intermediate custody processing cannot be inferred from the multiplier alone. This is mechanism analysis and does not give tax or investment advice.

## Event sample and cutoff

Cutoff **2026-11-26 19:59 UTC**. The unit is an underlying corporate action × token deployment. The sample was selected for public observability.

1. Audit all four AAPL cash ex-dates in the pinned 2026 Nasdaq history and match each to Apple IR. Use Ethereum xStocks at all four dates and the four surviving product lines for the common November date. Deployments other than xStocks were outside the earlier-date filter.
2. Include State Street’s September U.S. SPY distribution on Ondo Ethereum and xStocks Ethereum. Use the U.S. distribution row for ex, record and pay dates. Other ETFs and earlier SPY dates were outside the dividend sample.
3. Screen the 50-row public RHJ corporate-action response, spanning **October 29 through December 24, 2026 in API process dates**. It contains two completed forward splits as of the cutoff, SOXX and SNDK. For each, use RHJ, Ethereum xStocks and BNB Ondo. Add SNDK’s issuer-listed Base deployment. The response covers only the returned action dates and cannot establish the universe of 2026 splits.
4. Follow November MSFT and COST dividends into their December payment windows. Include the available canonical deployments under the scope below. Then track NVDA’s declared December dividend and SPY’s scheduled regular December distribution. Exclude the conditional December 31 SPY excise distribution until declared.

The primary historical output contains seven events and 16 observations. The cutoff capture adds six elapsed November observations across COST and MSFT, one open row and seven future deployment rows. [Manifest](../evidence/slice2/events.json) · [Baseline source rows inventory](SOURCES.md#original-evidence-inventory) · [Repair source probes inventory](SOURCES.md#original-evidence-inventory) · [Cutoff capture inventory](SOURCES.md#original-evidence-inventory)

## Deployment coverage

The xStocks surface is Ethereum. Coinbase is the public B20 Base issuance catalog. RHJ is the Robinhood Chain issuance API. Ondo is the two inspected Global Markets oracle deployments on Ethereum and BNB Chain. A registry listing alone does not establish historical registration, and the same issuer can have other chains, tokens and distribution surfaces.

| Asset | In-scope verified or queued addresses | Exclusion within inspected catalogs |
| --- | --- | --- |
| COST | COSTx Ethereum `0x4720b5e6421e6879132aed52040d56bb6e5cfeef`; COSTon BNB `0x34375f826fD3dD4E15F883d4F4786bB45eb705ac`; RHJ `0x4EA005168D7F09a7A0Ba9D1DEf21a479950E44C2` | Coinbase COSTc issuer metadata returned 404 and indicated the token was unlisted; Ethereum Ondo cataloged address reverts `AssetNotFound()` at checked height |
| MSFT | MSFTx Ethereum `0x5621737f42dae558b81269fcb9e9e70c19aa6b35`; MSFTon BNB `0x6Bfe75D1ad432050eA973C3A3DcD88F02e2444C3`; MSFTc Base `0xB200000000000000000000Ab99cFa739E253872B`; RHJ `0xe93237C50D904957Cf27E7B1133b510C669c2e74` | Ethereum Ondo cataloged address reverts `AssetNotFound()` at checked height |
| SOXX/SNDK | BNB Ondo SOXXon `0x2A3cbF64C8181DB4a25D41D4d7a7Db9984C59DAC`, SNDKon `0x4Fd67CB8CFEdc718BAc984b5936abE3330d0a2A4`, plus xStocks, RHJ and SNDKc in manifest | Both Ethereum Ondo addresses revert `AssetNotFound()` at checked heights |
| SPY/NVDA | SPYx Ethereum `0x90a2a4c76b5d8c0bc892a69ea28aa775a8f2dd48` plus the SPYon Ethereum, RHJ and NVDA deployments in the manifest | BNB SPYon and Ethereum NVDAon catalog listings fall outside the chosen SPY feed and NVDA BNB measurement surfaces |

Ethereum Ondo getter failures refer to oracle `0x9BC39DB6fbB44B91a48b8D5A6C208B82B1741bE6` at the pinned probes. BNB Ondo reads use `0xF4Fd8a1B412633e10527454137A29Db7Aa35F15e`. See the source response for exact Ethereum asset keys and block heights. [Registry and direct probes inventory](SOURCES.md#original-evidence-inventory)

## Capture and attribution

- Validate chain ID and limit search heights to the earlier of the as-of cutoff and tip minus 32 blocks. Find the first block at/after each timestamp, including repeated timestamps. Record scanned and planned windows. Scope logs by contract, event topic and indexed asset where applicable.
- Search both Ondo update topics. BNB sends one OR-filter per 1,000-block chunk to thirdweb. BNB PublicNode serves headers but returned an empty result at the known SOXXon application block. Use thirdweb for BNB archive logs, receipts and calls. Ethereum Blockscout receives separate topic queries and thirdweb is its narrow-range fallback. For RHJ read up to 3 million blocks per address/topic query on the mainnet endpoint. On provider range or result-size errors, bisect the interval. RHJ headers, chain identity and receipts use mainnet. Exact-height calls alone use Pinax with serialized requests and bounded backoff on 429 and transient RPC/HTTP failures.
- Verify receipt status, transaction hash, emitter, indexed asset and old/new words against both state calls. For a schedule, bracket its effective timestamp with adjacent linked blocks. For an immediate change, require the receipt block to match the effective block. Ondo split pins also archive both sides of the prior-evening pause boundary and both sides of the apply boundary. Pause status is reported on the same raw oracle read. The pins establish flags at the four sampled heights per asset. Changes between those heights and venue execution remain unknown.
- Deduplicate repeated logs that validate to one state transition. Multiple distinct applicable transitions remain ambiguous unless an independent issuer activation identifies one. November RHJ attribution is bounded to each observed ex-date transition in the manifest, retaining any payment-window candidates separately. The xStocks state-only fallback pins the published activation when no matching receipt candidate can be found and preserves other candidates. The subtraction from this activation reflects block placement. A unique raw change without supporting attribution is an `unattributed_candidate`. Its timing and conditional calculations appear in diagnostics, with the principal observed fields empty. Date, sign, magnitude and issuer records form the basis for inference where there is no action identifier.
- Pending, open, ambiguous and unresolved statuses preserve nulls and evidence. A complete unsuccessful window is `no_update_in_windows`; it establishes only the outcome of the scoped scan. Capture and replay both return status 1 on any `unresolved` row, after saving the snapshot and printing the entire row set. Provider or benchmark-source errors can be inspected separately. A targeted retry creates a fresh run.

The default search begins 30 hours before and ends 52 hours after ex-date midnight ET. For xStocks, Coinbase and RHJ add the pay-date window from 24 hours before through 72 hours after midnight ET, merging overlaps. The original and new historical overrides appear in the manifest and raw captures. COSTon and MSFTon use the known prior-evening 22-minute search window, which brackets their observed updates. Their xStocks rows search a two-hour window around the documented activation and also scan the payment window. NVDAon BNB covers December 2 00:00 UTC through December 3 02:00 UTC, allowing one full day beyond the overnight opening. A scoped result provides no finding about times outside those windows.

## Timing and amount

- Record the first changed block in UTC and New York time, whole calendar days from ex-date and payment, and offsets from 20:00 ET on the prior calendar day and 09:30 ET on the ex-date. The 20:00 calculation is a clock reference. The venue's actual overnight session can vary, especially over a weekend. Compare Ondo dividends to its possible 19:50–20:10 ET halt window. Compare xStocks contract or case-specific schedules to the current generic next-day 00:30 UTC reference. Coinbase’s Apple terms allow the issuer to choose the date after receiving a distribution. RHJ Condition 10.1 permits payout-date application or earlier prefunding. A cash `processDate` is a scheduling field. [Per-deployment comparisons](RESULTS.md#dividends)

- Observed bps is `10,000 × (new_wad − old_wad) / old_wad`. Split expected bps is `10,000 × (new_units / old_units − 1)`. Store the signed cross-product residual `after_wad × old_units − before_wad × new_units`. Decimal output uses eight places and exactness uses integer equality. xStocks EVM balances are scaled. Coinbase and RHJ raw ERC-20 balances differ from UI-scaled balances. Ondo’s `sValue` is an oracle price input with separate pause and display logic.

- Report dividends as basis points of multiplier change. For denominator sensitivity, divide gross or conditional net cash per underlying share by the prior regular close or by that close less the gross dividend, then multiply by 10,000. Compare observed minus scenario in bps. Use 70% of gross as the illustrative xStocks equity scenario. A match means the absolute residual is at most 0.00000001 bps. Also compare the February and November Apple pay-date closes. The historical export retains its original selected comparator, which uses that pay-date close for Coinbase. Nasdaq close refetch uses a multi-day query and requires the exact cited date. Capture waits until 18:00 ET on the relevant cutoff day. Use `assetclass=etf` for SPY and match CUSIP 78462F103 and ex-date against the State Street workbook. Missing amounts or valid price references leave the scenario null. Stated rates and illustrative assumptions are identified separately. The prior-close probe for September SPY returned no rows. The older gross benchmark is a separate illustrative stale-quote calculation. [Price sources and dates](SOURCES.md#dividend-reference-prices) · [Public scenario table](RESULTS.md#dividend-denominator-sensitivity)

- For total-return pricing, pin decimals and `latestRoundData` at the multiplier boundary and 150 Ethereum blocks later. Compare the held underlying quote × `sValue` with asynchronous calculated and issuer API feeds. Quote age, heartbeat and deviation threshold are separate facts. The current directory thresholds describe the present feed configuration.

## Supplemental November RHJ capture

The November RHJ capture is retained as predecessor evidence. The checked-in producer now freshly reproduced both exact wide ex-date queries: MSFT blocks 116,947,110–119,760,784 and COST blocks 120,957,610–123,551,667. The archived getter values and transaction proofs match the predecessor. See the [public chain verification command](../README.md#run-it).

RHJ’s November records name the assets, amounts and December process dates. COST’s issuer API ID also appears on an unrelated regular dividend. Disambiguate by type, gross amount and date. Payment windows are still future at this cutoff. [Original RHJ snapshot inventory](SOURCES.md#original-evidence-inventory) · [Current producer snapshot inventory](SOURCES.md#original-evidence-inventory)
