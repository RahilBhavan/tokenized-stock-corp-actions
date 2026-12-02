# Sources

Primary sources, original capture checksums and public reproduction limits.

## Initial source capture

Access date for the following initial entries 2026-11-26. The source column identifies the author of the evidence. Explorer-hosted deployed source and public node results are primary technical evidence. Offering terms and product docs represent issuer statements. See the [original evidence inventory](#original-evidence-inventory) for saved file hashes.

## Underlying securities

| Source | Type | Claim / evidence |
| --- | --- | --- |
| [Apple Q4 release, November 2](https://www.apple.com/newsroom/2026/11/apple-reports-fourth-quarter-results/) | Primary issuer IR | $0.27 declared, November 12 record, November 16 payment. Fetched page SHA-256 `e95615756fa7887dc57d0a4b494a756d4ab3db2b9d809c0f888add0df2d2d891`. |
| [Nasdaq AAPL dividend history API](https://api.nasdaq.com/api/quote/AAPL/dividends?assetclass=stocks) | Primary exchange | November 12 ex-date. Captured the exact matching data row. |
| [State Street U.S. ETF distribution history](https://www.ssga.com/us/en/individual/resources/documents/etf-dividend-distributions) | Primary fund sponsor | SPY row for September 18, 2026. USD 1.888834 per unit and October 30 payment. [Issuer workbook](https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx) and selected cells from worksheet row 9192. The capture includes the workbook SHA-256. |

## xStocks

| Source | Type | Claim / evidence |
| --- | --- | --- |
| [xStocks product catalog](https://xstocks.com/products) | Primary issuer product registry | AAPLx Ethereum address from the embedded product object. |
| [xStocks developer multiplier guide](https://docs.xstocks.fi/developers/multipliers.md), [dividend and split guide](https://docs.xstocks.fi/docs/dividends-and-stock-splits.md) and [product legal overview](https://docs.xstocks.fi/docs/product-legal-overview) | Primary issuer docs | EVM rebases; general 00:30 UTC activation wording; withholding qualified as applicable; Backed Assets (JE) Limited tracker certificates. Developer guide SHA-256 `ce69ec5ca5cd20dea4b6e266410958b6cc29982fb0c1942ca0b1d577ad200908`. |
| [AAPLx Ethereum multiplier history](https://api.xstocks.fi/api/v2/public/assets/AAPLx/multiplier/history?page=0&pageSize=10&network=Ethereum) | Primary issuer API | Dividend label and case-specific activation. |
| [Backed AAPLx product page](https://assets.backed.fi/products/apple-xstock) and [August 2025 AAPLx Final Terms](https://www.lb.lt/uploads/prospectuses/docs/56851_d75fd29bdc01e77344e458eb95100611.pdf) | Primary issuer page and regulator-hosted issuer terms | Backed Assets (JE) Limited, Apple tracker certificate, product 18, ISIN CH1436219187. The original audit used indexed copies. Direct Backed page served an access-restricted page and direct regulator PDF request served an anti-bot response. The contract address is sourced from the issuer's public registry. |
| [BackedAutoFeeTokenImplementation source and ABI](https://eth.blockscout.com/api/v2/smart-contracts/0x65c40D624Af3B18C109fBF87B7DEff34CdC5f19b) | Primary deployed contract artifact | Multiplier reads and schedule events. Relevant ABI entries. The implementation slot was read at the sample block. |

## Ondo

| Source | Type | Claim / evidence |
| --- | --- | --- |
| [Ondo Global Markets token list, commit c2741088](https://raw.githubusercontent.com/ondoprotocol/ondo-global-markets-token-list/c2741088e2a3b323ee8c42bcbf6f010cd7476f86/tokenlist.json) | Primary issuer registry | AAPLon Ethereum and BNB Chain and SPYon Ethereum identities. Captured rows. Original SHA-256 `8dfddd09b29d8529ead98ad6bd34fa1786e083af508898ac4f929bc10d8c141c`. |
| [AAPLon Final Terms](https://www.lb.lt/uploads/prospectuses/docs/62701_fa1a5c12373d3a1bfb3be77b622aba01.pdf) | Primary regulator-hosted issuer terms | Product 1, ISIN VGG7001AAB04, Ondo Global Markets (BVI) Limited and Apple underlying. Reviewed indexed copy. Direct PDF request received HTTP 403. |
| [GMToken source, commit 4409cdac](https://raw.githubusercontent.com/ondoprotocol/rwa-contracts/4409cdac96f26bdce584c1078aa7a968dd937dc9/contracts/globalMarkets/GMToken.sol) and [Ethereum AAPLon explorer metadata](https://eth.blockscout.com/api/v2/smart-contracts/0x14c3abF95Cb9C93a8b82C1CdCB76D72Cb87b2d4c) | Primary issuer code and deployed artifact | Beacon-proxy token and the ERC-20 settlement implementation. Separate issuer oracle supplies measured adjustment state. |
| [Corporate actions](https://docs.ondo.finance/ondo-stocks/corporate-actions.md), [token and quote pricing](https://docs.ondo.finance/ondo-stocks/token-and-quote-pricing.md), [fees and taxes](https://docs.ondo.finance/ondo-stocks/fees-and-taxes.md) | Primary issuer docs | Ex-date overnight session opens 20:00 ET the prior evening, pricing and BNB Chain display scaling, 30% for U.S. company dividends and potential exceptions for fixed-income ETF distributions. |
| [Multiplier integration guide](https://docs.ondo.finance/developer-guides/shares-multiplier-integration-guide.md) and [AAPLon multiplier API](https://api.gm.ondo.finance/v1/assets/AAPLon/shares-multiplier?range=1month) | Primary issuer docs and API | Docs show API key requirement; anonymous Apple request returned HTTP 403. Response. |
| [Chainlink Ondo GM feed methodology](https://docs.chain.link/data-feeds/tokenized-equity-feeds/ondo) | Primary feed provider | Total-return price uses stock price × `sValue`; oracle pause is consumed by the feed. Establishes method and does not establish coverage for each issuer token on each chain. |
| [Ethereum SyntheticSharesOracle](https://eth.blockscout.com/api/v2/smart-contracts/0x9BC39DB6fbB44B91a48b8D5A6C208B82B1741bE6) and [BNB Chain SyntheticSharesOracle](https://bscscan.com/address/0xF4Fd8a1B412633e10527454137A29Db7Aa35F15e#code) | Primary deployed contract artifacts | `getSValue(address)`, `SValueUpdated`, `AssetNotFound` and scheduled corporate-action ABI. Ethereum ABI selection. Asset registration/exposure is verified independently by calls and indexed logs. |

## Coinbase

| Source | Type | Claim / evidence |
| --- | --- | --- |
| [Base stock directory](https://www.base.org/stocks) and [Coinbase AAPLc metadata](https://api.coinbase.com/v1/tokenized-stocks/metadata/AAPLc) | Primary affiliated chain and issuer registry | Canonical Base deployment and prospectus pointer. Raw metadata. |
| [B20 overview](https://www.base.org/blog/b20-tokenized-stocks-on-base) and [Cobalt B20 code spec, commit b97145b2](https://raw.githubusercontent.com/base/base-std/b97145b22f7152505c2bdc448fff69d710528d9a/changelog/02_Cobalt_B20Asset_multiplier.md) | Primary protocol docs | Multiplier units, corporate action reinvestment, scheduling or immediate updates and co-emitted events. |
| [Apple CB Certificates approved prospectus](https://www.adgm.com/globalassets/market-disclosure/content/prospectus/coinbase-onchain-spv-ltd---apple-cb-certificates---prospectus-20260804_08_04_2026_16-16-31.pdf) | Primary regulator-hosted issuer terms | Coinbase Onchain SPV Ltd; beneficial interest through certificates; Deposit Ratio, 30% withholding subject to treaty and 5% on gross. See Summary tax and distribution rows and detailed fee provisions. SHA-256 `e1c79ee7b7eb84aa3cabef938ef2d5de752dfcbf36e4e0c5ef4fc276d1b3b47b`. |
| [Coinbase corporate action 399166b9](https://api.coinbase.com/v1/tokenized-stocks/corporate-actions/399166b9-8068-42a5-8924-8ce881d49376) | Primary issuer API | Action identified from the onchain `Announcement` URI. |

## Robinhood

| Source | Type | Claim / evidence |
| --- | --- | --- |
| [Robinhood Chain Stock Tokens](https://docs.robinhood.com/chain/stock-tokens/), [stock token API schema](https://docs.robinhood.com/chain/stock-token-apis/), [ERC-8056](https://eips.ethereum.org/EIPS/eip-8056) | Primary platform and interface docs | `uiMultiplier`, raw amount semantics, current/pending multiplier and `processDate` meaning. Documentation examples were not used as event data. |
| [RHJ assets](https://api.robinhood.com/rhj/assets) and [corporate actions](https://api.robinhood.com/rhj/corporate-actions) | Primary issuer API | AAPL asset and completed cash dividend selected from full response arrays. |
| [RHJ Apple Final Terms, Series 14](https://cdn.robinhood.com/assets/robinhood/legal/rhj_final_terms_for_tokenised_debt_securities_linked_to_apple.pdf) | Primary issuer terms | ISIN JE00BX9H9M76, canonical securities ledger address (page 2), net dividend benefit clause and §871(m) withholding terms (pages 7–8). SHA-256 `be329df5175bb749d06b2ae623489921c0fe919a8fe6c08a65a1f8cd2d245a02`. |
| [October 2026 Form 10-Q](https://investors.robinhood.com/static-files/466e36e8-49f5-42be-ba40-e32c0e3fff7c), [Classic handling](https://robinhood.com/eu/en/support/articles/corporate-actions-for-stock-tokens/), [RHEU customer terms](https://cdn.robinhood.com/assets/robinhood/legal/eu-crypto-user-agreement.pdf), [RHEU instrument and risks disclosure](https://cdn.robinhood.com/assets/robinhood/legal/description_of_services_financial_instruments_and_risks_eu.pdf) | Primary filing, issuer support and contractual disclosures | Separates RHJ and Classic. Classic terms describe customer position adjustments, token burns on closing and split rebases. Classic cash dividend reporting is account-based. |

## Dividend terms and timing

Source passages rechecked November 27, 2026 UTC. The references describe published terms and product operation. The dated case records and block pins establish the observed timing in the report.

| Product | Timing and amount reference |
| --- | --- |
| xStocks | [Multiplier Updates](https://docs.xstocks.fi/developers/multipliers.md) gives 00:30 UTC the day after ex-date. [Dividend guide](https://docs.xstocks.fi/docs/dividends-and-stock-splits.md) describes applicable withholding. The specific issuer and contract schedules are compared with the current generic clock in [Results](RESULTS.md#dividends). |
| Ondo | [Corporate Actions](https://docs.ondo.finance/ondo-stocks/corporate-actions.md) describes a possible 19:50–20:10 ET halt and ETF exceptions. [Fees and taxes](https://docs.ondo.finance/ondo-stocks/fees-and-taxes.md) describes 30% withholding on U.S. company dividends. |
| Coinbase | [Apple CB Certificates prospectus](https://www.adgm.com/globalassets/market-disclosure/content/prospectus/coinbase-onchain-spv-ltd---apple-cb-certificates---prospectus-20260804_08_04_2026_16-16-31.pdf), Conditions 4.1 and 6.1(i), gives the issuer discretion over effective dates and describes reinvesting received cash where practicable. See the withholding and distribution fee terms above. [B20 multiplier specification](https://raw.githubusercontent.com/base/base-std/b97145b22f7152505c2bdc448fff69d710528d9a/changelog/02_Cobalt_B20Asset_multiplier.md) describes scheduled and immediate activation. |
| RHJ | Final Terms for [Apple, Series 14](https://cdn.robinhood.com/assets/robinhood/legal/rhj_final_terms_for_tokenised_debt_securities_linked_to_apple.pdf), [Microsoft, Series 7](https://cdn.robinhood.com/assets/robinhood/legal/rhj_final_terms_for_tokenised_debt_securities_linked_to_microsoft.pdf) and [Costco](https://cdn.robinhood.com/assets/robinhood/legal/rhj_final_terms_for_tokenised_debt_securities_linked_to_costco.pdf) describe the dividend benefit net of issuer costs and general 30% withholding. The [Base Prospectus](https://cdn.robinhood.com/assets/robinhood/legal/rhj_base_prospectus.pdf) and [November 9 supplement, §8.4](https://cdn.robinhood.com/assets/robinhood/legal/rhj_base_prospectus_supplement_09_november_2026.pdf) give payout or discretionary prefunding as the timing in Condition 10.1. The supplement states that its amendments extend to outstanding products. [API schema](https://docs.robinhood.com/chain/stock-token-apis/#corporate-actions) defines cash `processDate` separately from onchain activation. |

Microsoft and Costco Final Terms SHA-256 values were respectively `b369a87f0985c0db6b05b7a069fe9b92996d17bbc7c50f492a31ced372201a90` and `7719aa6235095d24f3b3f745720b7b774e9103b51fa20aef1e203b4e2d5dae94`.

The RHJ Base Prospectus and November 9 supplement SHA-256 values were respectively `e3b4697a4831723867f71caaf567af7cdd882bafcd1e1b39d7d5fd338916db46` and `978eea67a47d5bb63f184a1efa419118166301ee94806e94f91f3fec710d29b9`.

## Dividend reference prices

For all cash amounts and ex-dates use the [dated issuer and exchange references](#slice-2-sources). Use the following exact **regular-session** close dates for the reported benchmark. Full downloaded provider response files remain in authorized local storage, while the six unrounded closes for the core xStocks equity table are committed directly in `scripts/dividend_scenarios.py` as `SOURCE_CLOSES`: `278.12`, `293.32` and `313.33` for February, May and August Apple (each independently corroborated by the SEC EDGAR Form 424B2 filings below), and `355.63`, `508.29` and `1097.91` for November Apple, Microsoft and Costco (from the dated Nasdaq historical price rows below). Seven additional earlier-2026 Nasdaq prior-day closes for MSFT, COST and NVDA (`EARLIER_2026_CLOSES`) support the expanded 13-event xStocks check.

| Underlying | Price date(s) | Source |
| --- | --- | --- |
| AAPL | February 6, May 8, August 7 and November 11, 2026 (cum-close). November 16 (pay close). | [Nasdaq historical prices](https://api.nasdaq.com/api/quote/AAPL/historical?assetclass=stocks&fromdate=2026-02-01&todate=2026-11-16&limit=250) (Feb/May/Aug also corroborated via [EDGAR 424B2](#apple-close-corroboration)) |
| MSFT | February 18, May 20, August 19 and November 18, 2026 (cum-close) | [Nasdaq historical prices](https://api.nasdaq.com/api/quote/MSFT/historical?assetclass=stocks&fromdate=2026-02-01&todate=2026-11-18&limit=250) |
| COST | October 29 and November 23, 2026 (cum-close) | [Nasdaq historical prices](https://api.nasdaq.com/api/quote/COST/historical?assetclass=stocks&fromdate=2026-10-20&todate=2026-11-23&limit=30) |
| NVDA | March 10, June 3 and September 9, 2026 (cum-close) | [Nasdaq historical prices](https://api.nasdaq.com/api/quote/NVDA/historical?assetclass=stocks&fromdate=2026-03-01&todate=2026-09-15&limit=250) |
| SPY | September 2026 prior close unavailable. | [Nasdaq ETF close probe](https://api.nasdaq.com/api/quote/SPY/historical?assetclass=etf&fromdate=2026-09-11&todate=2026-09-17&limit=10) and separate [pinned stale quote example](RESULTS.md#ondo-total-return-price-path) |

The ex-adjusted denominator subtracts the full cash distribution from the cum-close. This is a mechanical sensitivity calculation. Conditional cash numerators follow the [product terms](#dividend-terms-and-timing). In `scripts/dividend_scenarios.py`, the main scenario table uses the published eight-decimal gross yields to recompute the cum-close and ex-adjusted columns, while `--xstocks` (and `--expanded`) also adds the third, source-close column from `SOURCE_CLOSES` (and `EARLIER_2026_CLOSES`). Re-check a recent close live against Nasdaq with `python3 scripts/dividend_scenarios.py --live-close <KEY>` (Nasdaq's narrow-window endpoint returns empty for older dates) or supply an independently sourced close for any key with `python3 scripts/dividend_scenarios.py --check-close <KEY> <USD>`.

### Apple close corroboration

The original benchmark uses Nasdaq regular-session data. Its dated refetch returned no usable close for the three older Apple events during round two. Dated SEC EDGAR filings corroborate those benchmark inputs without relying on Nasdaq's current historical window. Checked November 27, 2026 UTC.

| Event key | Underlying close (ET date) | Public filing and location | Recomputed gross yield (bps) |
| --- | --- | --- | ---: |
| `AAPL-2026-02-09` | 2026-02-06 | [Citi 424B2](https://www.sec.gov/Archives/edgar/data/200245/000191870426003581/form424b2.htm), Apple Inc., Historical Information, PS-10 | 9.34848267 |
| `AAPL-2026-05-11` | 2026-05-08 | [Barclays Bank PLC 424B2](https://www.sec.gov/Archives/edgar/data/312070/000095010326007097/dp246569_424b2-8826ms.htm), Apple Inc. common stock overview, p. 19 | 9.20496386 |
| `AAPL-2026-08-10` | 2026-08-07 | [Citi 424B2](https://www.sec.gov/Archives/edgar/data/200245/000095010326012183/dp251652_424b2-us26p1850d.htm), Apple Inc., Historical Information, PS-10 | 8.61711295 |

Read each filing's **dated AAPL closing value** in the indicated section. In a clean checkout, enter the value in USD without currency or grouping symbols at each prompt. The command compares `10,000 × declared cash / entered close` to the published yield at eight decimals. For a reverse check from the published yields, use `P = 10,000 × declared cash / published gross yield` to reconstruct the comparator to cents for these three events. That reverse calculation uses a rounded input and by itself only checks internal consistency.

```bash
(
  set -e
  for entry in 'AAPL-2026-02-09 2026-02-06' 'AAPL-2026-05-11 2026-05-08' 'AAPL-2026-08-10 2026-08-07'; do
    read -r key close_date <<< "$entry"
    read -r -p "AAPL USD close on $close_date from EDGAR: " close
    python3 scripts/dividend_scenarios.py --check-close "$key" "$close"
  done
)
```

The filings are contemporaneous disclosures by the note issuers and corroborate the numerical benchmarks at cent precision. Citi and Morgan Stanley cite Bloomberg for their closing histories. These documents do not establish exchange response bytes or prices used by xStocks. The [SEC's EDGAR access policy](https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data) permits public reading and downloading. This check uses reader-supplied input and publishes derived yields without copying any filings, price rows or histories.

For the February pay-date sensitivity, use the February 12 AAPL Initial Value in the [TD pricing supplement on EDGAR](https://www.sec.gov/Archives/edgar/data/947263/000114036126005424/ef20065717_424b2.htm). Its terms designate the Nasdaq official close for this reference asset. For November pay-date sensitivity, use the November 16 Nasdaq close above or rerun `python3 scripts/dividend_scenarios.py --live-close AAPL-2026-11-12-pay`. In both cases divide 70% of the Apple dividend by that day's close and multiply by 10,000. These are secondary comparisons using the same illustrative cash assumption.

## Prior art

Search and source checks ran November 27, 2026 UTC. The search sampled public web results for `tokenized equity corporate actions empirical block timestamps split dividend audit token multiplier xStocks Ondo Coinbase Robinhood`, `Chainlink Handling Stock Splits Data Streams staleness`, `DeGate xStocks Ondo dividends rebasing Kraken` and `Ondo stock corporate actions halt status`. It also followed named sources from the round-two review and checked Robinhood-specific action indexes. The comparison is bounded to accessible material reviewed on that date.

| Source | Coverage |
| --- | --- |
| [RWA.xyz, Robinhood’s Tokenized Stocks](https://app.rwa-xyz.com/blog/robinhoods-tokenized-stocks-the-good-the-bad-and-the-fix) and [Tokenized Stocks dashboard](https://app.rwa-xyz.com/stocks) | A mechanism taxonomy and interoperability critique, plus separate market sizing and activity metrics. |
| [Chainlink Data Streams, Handling Stock Splits](https://docs.chain.link/data-streams/tokenized-asset-streams/handling-stock-splits), [Tokenized Equity Feeds](https://docs.chain.link/data-feeds/tokenized-equity-feeds) and [Ondo feed methodology](https://docs.chain.link/data-feeds/tokenized-equity-feeds/ondo) | Integrator guidance for activation, pauses and reopening. The feed guidance covers freezes and staleness checks, and the Ondo methodology explains how the multiplier enters the price. |
| [DeGate Playbook, tokenized stock dividends](https://degate.com/playbook/tokenized-stock-dividends-mechanisms/) | Editorial comparison of xStocks rebasing, Ondo total-return pricing and Dinari stablecoin payments. |
| [Kraken xStocks support](https://support.kraken.com/gb/articles/corporate-actions-xstocks-kraken-app) and [xStocks multiplier guide](https://docs.xstocks.fi/developers/multipliers.md) | Customer-facing balance treatment and issuer-supplied mechanics and activation history. |
| [Ondo Stocks Status](https://status.ondo.finance/market) and [Ondo Stocks](https://ondo.finance/ondo-stocks) | Issuer status and upcoming actions, including issuer-disclosed mint and redemption halts. The live status page is a point-in-time source. |
| [Stork, corporate actions and backing](https://www.stork.network/research/tokenized-stocks-corporate-actions-dividends-splits) and [ClearTrace, effective multipliers](https://cleartracedata.com/research/tokenized-equity-multiplier) | Multiplier examples and cross-platform effects on holdings, plus an empirical Solana check of stale versus effective multiplier fields. |
| [US Tech Automations, stock actions ledger](https://ustechautomations.com/feeds/actions-ledger) and [Oct 8 public file](https://ustechautomations.com/feeds/actions-ledger/sample.json) | The file's `read_date` is October 8, 2026. The NVDAx, GOOGLx and AAPLx rows report a step of 0.7× gross yield and use the ex-date regular open to judge timing. Only the public sample was inspected. |
| [Robinhood Stock Token API](https://docs.robinhood.com/chain/stock-token-apis/#corporate-actions), [QuickNode corporate action index](https://www.quicknode.com/docs/robinhood/stock-token-api/qn_getCorporateActions) and [robin.bot actions](https://robin.bot/actions) | RHJ action records, applied and scheduled multipliers, and, in QuickNode's schema, event block numbers and transactions. An emitted schedule can precede the first changed state. |

**August Apple overlap, verified from the October 8 file.** The ledger's AAPLx row uses issuer history with `network=Solana`. It gives the August 10 ex-date, August 7 close of $313.33, August 8 00:30:00 UTC activation and multiplier 1.0026642076 → 1.0032690125. Rounding this audit's Ethereum AAPLx values to ten decimals gives the same pair, and the issuer activation agrees. Ethereum's first changed block is 11 seconds later. This is corroboration of the same issuer action across sources and deployments. The step ratio is already in the ledger. The eight-decimal bps confirmation across six xStocks observations adds four close matches and two exceptions, February and November Apple. [Ethereum observation](../evidence/slice2/historical-results.ndjson) · [Six xStocks checks](RESULTS.md#xstocks-equity-dividend-checks)

**What the archive adds.** The ledger's August AAPLon row uses a Solana mint reading and says the previous multiplier is unavailable. Its September 18 value, 1.0033760737, agrees to ten decimals with the post-August BNB value. The August 10 BNB receipt and before/after state supply the earlier BNB timestamp and the 6.03269 bps step. The Solana reading corroborates the level only. The file lists August Coinbase and Robinhood as unknown. This audit adds a likely August RHJ transition and measures RHJ and Coinbase in the later November Apple event. The August Coinbase probes below have limited coverage. Across sampled events the audit adds product-specific timing references, exact split integer residuals and dividend denominator sensitivity. [Earlier Apple evidence](RESULTS.md#earlier-apple-dividends) · [Timing references](RESULTS.md#what-the-timing-references-establish)

## Earlier Apple source checks

Verified November 27, 2026 UTC. Apple IR establishes the cash amounts, record dates and payment dates. Use the pinned Nasdaq history for the ex-dates and dated EDGAR filings for the prior-close inputs. [February release](https://www.apple.com/newsroom/2026/01/apple-reports-first-quarter-results/) · [May release](https://www.apple.com/newsroom/2026/04/apple-reports-second-quarter-results/) · [August release](https://www.apple.com/newsroom/2026/07/apple-reports-third-quarter-results/) · [Source inventory](#original-evidence-inventory) · [Close corroboration](#apple-close-corroboration)

- **Ondo BNB.** For the pinned AAPLon oracle key, the February 5 probe at block 79,342,341 returned `0x470cbf47` (`AssetNotFound()`). The linked February 8 evening blocks show the key registered and changing. Bookend calls around May and August and the pre-November value agree with the selected transitions. Each 19:50–20:10 ET search used both update topics and the indexed Apple address. The selected receipts emit `SValueUpdated` with exact before/after values and carry no dividend identifier. [Current issuer timing reference](https://docs.ondo.finance/ondo-stocks/corporate-actions.md) · [Public pins](../evidence/rpc-requests.json)
- **Robinhood Jersey.** The Q3 Form 10-Q dates the RHJ product's introduction to July 2026. Robinhood Chain block 1 is April 30 at 16:52:11 UTC, after the February cash event. Pinax `eth_getCode` for the issuer-listed RHJ Apple address returned `0x` at blocks 118 (May 7 at 08:22:15 UTC) and 3,031 (May 18 at 00:02:44 UTC, after the May payment window), with bytecode at 28,900,533 (August 6 at 00:00:00 UTC). The corresponding UI multiplier was 1.0 on August 6 and 1.000566080061092436 at 38,389,274 (August 17 at 00:00:00 UTC) and 109,623,865 (November 9 at 00:00:00 UTC). The issuer action endpoint returned 50 rows with process dates October 29–December 24 on this check. Its Apple cash row refers to November. The public API schema documents no historical selector for this route. August attribution relies on the one address- and topic-scoped schedule in blocks 31,415,986–37,672,001, the adjacent state, the payment date and the size of the step. [Q3 Form 10-Q on EDGAR](https://www.sec.gov/Archives/edgar/data/1783879/000178387926000167/hood-20260930.htm) · [RHJ assets](https://api.robinhood.com/rhj/assets) · [Issuer actions](https://api.robinhood.com/rhj/corporate-actions) · [API schema](https://docs.robinhood.com/chain/stock-token-apis/#corporate-actions)
- **Coinbase Base control.** At the issuer-listed AAPLc address, public thirdweb served August 8 and 17 archive calls at blocks 49,678,927 and 50,067,727. `uiMultiplier()` reverted and the legacy `multiplier()` returned 1.0 on both sides. Base PublicNode returned HTTP 403 on the archive probe. These bookends give no August change to attribute and leave intermediate behavior unverified. [AAPLc metadata](https://api.coinbase.com/v1/tokenized-stocks/metadata/AAPLc)

To recheck the February exclusion on Robinhood Chain, request block `0x1` with `eth_getBlockByNumber` from its [public RPC](https://rpc.mainnet.chain.robinhood.com). Recheck the May through August code controls directly with Pinax.

```bash
for block in 0x76 0xbd7 0x1b8fcb5; do
  curl -fsS https://robinhood.rpc.pinax.network -H 'Content-Type: application/json' \
    --data '{"jsonrpc":"2.0","id":1,"method":"eth_getCode","params":["0xaF3D76f1834A1d425780943C99Ea8A608f8a93f9","'"$block"'"]}' |
    jq -er '.result | if . == "0x" then "no bytecode" elif type == "string" and startswith("0x") then "bytecode present" else error("missing bytecode response") end'
done
```

To reacquire the four earlier Apple observations and replay the captured snapshot, run from the repository root with a new output directory. For a single pinned archive check, use `python3 scripts/verify_results.py --live AAPL-2026-08-10-ondo-bnb` or swap in another target below.

```bash
(
  set -euo pipefail
  mkdir -p data
  run_dir="$(mktemp -d data/apple-followup-XXXXXXXX)"
  python3 scripts/audit.py capture --as-of 2026-11-26T19:59:00Z \
    --target AAPL-2026-02-09-ondo-bnb --target AAPL-2026-05-11-ondo-bnb \
    --target AAPL-2026-08-10-ondo-bnb --target AAPL-2026-08-10-rhj-rh \
    --snapshot "$run_dir/snapshot.json" > "$run_dir/capture.ndjson"
  python3 scripts/audit.py replay --snapshot "$run_dir/snapshot.json" > "$run_dir/replay.ndjson"
  cmp "$run_dir/capture.ndjson" "$run_dir/replay.ndjson"
)
```

The November 27 source capture hashes are `0db8784675016c3a0b5551558a7bb1314d59b38d86726826ec76bd22be859a4a` for the ledger JSON sample, `073aa56ca09656f6a190a624e37c9f0d1a027113ea3f023c09e5dcb8fd4f06e6` for the RHJ action response, and `e0c03031a43f36b254937c37797714691ea0f155be2af42876e3473f0ef06aa9` for the four-target chain snapshot. The response bytes stay outside Git. The clean export carries request pins and original measurements. Fresh provider envelopes and rolling catalogs may differ.

## Read endpoints and failures

The [public request pins](../evidence/rpc-requests.json) identify the providers and height-tagged calls for the measured rows. Provider limitations are observations as of the capture.

- Ethereum public [dRPC](https://eth.drpc.org) served historical state and receipts for xStocks and Ondo. Ethereum [PublicNode](https://ethereum-rpc.publicnode.com) demanded a personal token for sampled archive reads and returned null for the older xStocks receipt. [1RPC](https://1rpc.io/eth) intermittently lacked the historical state. [Blockscout Ethereum](https://eth.blockscout.com/api) provided a keyless xStocks log via its legacy logs API. The original archive includes the explorer queries and responses.
- Base [PublicNode](https://base-rpc.publicnode.com) served the before/after values and receipts. A broad log scan returned a 50,000-block range cap. The final replay uses explicit receipt hashes.
- Robinhood's [default mainnet RPC](https://rpc.mainnet.chain.robinhood.com) served logs and the schedule receipt but returned historical-state unavailable for the old call. [Pinax](https://robinhood.rpc.pinax.network) served the exact archive reads. [Robinhood network docs](https://docs.robinhood.com/chain/connecting/) list both. [Explorer contract API](https://robinhoodchain.blockscout.com/api/v2/smart-contracts/0xaF3D76f1834A1d425780943C99Ea8A608f8a93f9) returned an anti-bot page during the probe.
- BNB Chain [thirdweb](https://56.rpc.thirdweb.com) served exact historical state and receipts with no key. [PublicNode](https://bsc-rpc.publicnode.com), [BNB Chain dataseed](https://bsc-dataseed.bnbchain.org) and [1RPC](https://1rpc.io/bnb) did not serve archive state at those tags. The public thirdweb logs route also caps the scan range. Replay targets a receipt after locating the state-changing block.

REST history and embedded catalog data can change. Use the event dates and identifiers in the analysis to select the relevant records from an authorized source. Contract receipts and heights remain the live replay targets.

## Slice 2 sources

All additional sources were accessed November 26, 2026. The [machine-readable manifest](../evidence/slice2/events.json) links each issuer or exchange record to its event and deployment. Selected primary source rows and the captured RPC evidence supply the replay inputs. Slice 1 RPC remains the evidence for the common Apple date and the SPY oracle change.

| Source | Type | Claim |
| --- | --- | --- |
| [Apple January 29](https://www.apple.com/newsroom/2026/01/apple-reports-first-quarter-results/), [April 30](https://www.apple.com/newsroom/2026/04/apple-reports-second-quarter-results/), [July 30](https://www.apple.com/newsroom/2026/07/apple-reports-third-quarter-results/) and [November 2](https://www.apple.com/newsroom/2026/11/apple-reports-fourth-quarter-results/) | Primary issuer releases | Declared cash, record date and pay date for four Apple dividends. |
| [Nasdaq AAPL cash rows](https://api.nasdaq.com/api/quote/AAPL/dividends?assetclass=stocks) and [Nasdaq AAPL historical trading rows](https://api.nasdaq.com/api/quote/AAPL/historical?assetclass=stocks&fromdate=2026-02-01&todate=2026-11-16&limit=250) | Primary exchange data | Four AAPL ex-dates and exact close rows. Close fields supply independent price comparators. |
| [iShares October 23 SOXX prospectus supplement](https://www.ishares.com/us/literature/sai/sai-ishares-trust-3-31.pdf), [MIAX November 4 alert](https://www.miaxglobal.com/alert/2026/11/04/miax-exchange-group-options-markets-corporate-action-alert-ishares-etf-1) | Primary issuer filing and options exchange notice | 3 new shares per 1, November 3 record, November 4 distribution and November 5 split-adjusted trading. |
| [Sandisk November 19 Form 8-K](https://investor.sandisk.com/static-files/91c17135-5e20-4671-820e-736c80b4765c), [October 29 FAQ](https://investor.sandisk.com/static-files/adc41ac6-9db7-4e6a-a29f-f73c1a0123e4) and [MIAX November 19 alert](https://www.miaxglobal.com/alert/2026/11/19/miax-exchange-group-options-markets-corporate-action-alert-sandisk-0) | Primary issuer and options exchange | Filed and effectuated 8-for-1 split, November 9 record, November 19 post-close implementation, November 20 split-adjusted trading. |
| [xStocks catalog](https://xstocks.com/products), [SOXXx history](https://api.xstocks.fi/api/v2/public/assets/SOXXx/multiplier/history?page=0&pageSize=10&network=Ethereum), [SNDKx history](https://api.xstocks.fi/api/v2/public/assets/SNDKx/multiplier/history?page=0&pageSize=10&network=Ethereum), [AAPLx history](https://api.xstocks.fi/api/v2/public/assets/AAPLx/multiplier/history?page=0&pageSize=10&network=Ethereum) | Primary issuer API | Addresses, type, timestamps and multiplier values. AAPL history is in slice 1. |
| [RHJ assets](https://api.robinhood.com/rhj/assets) and [actions](https://api.robinhood.com/rhj/corporate-actions) | Primary issuer API | Product and network identity, enumerated API counts, split ratios and effective dates, cash process dates. The COST special-dividend row repeats in the original response. A separate regular dividend shares its ID, so use full type, amount and date context. |
| [Coinbase SNDKc metadata](https://api.coinbase.com/v1/tokenized-stocks/metadata/SNDKc) and [applied action record](https://api.coinbase.com/v1/tokenized-stocks/corporate-actions/4d449eba-9206-4c35-8c1e-921c20e864d5) | Primary issuer API | Canonical Base token, split type, ratio, announcement IDs and applied time. The final `Announcement` co-emits with the schedule update captured in the snapshot. |
| [NVIDIA November 17 newsroom release](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027/), [Nasdaq NVDA cash rows](https://api.nasdaq.com/api/quote/NVDA/dividends?assetclass=stocks), [NVDAc metadata](https://api.coinbase.com/v1/tokenized-stocks/metadata/NVDAc), [NVDAc prospectus](https://api.coinbase.com/v1/tokenized-stocks/prospectus/NVDAc.pdf) | Primary equity issuer, exchange and token issuer | December 2 ex and record, December 23 pay, $0.25 per share, Base deployment, conditional 30% withholding and 5% distribution fee on gross. Prospectus digest in source rows. |
| [State Street 2026 distribution schedule](https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf), [U.S. historical distributions](https://www.ssga.com/us/en/individual/resources/documents/etf-dividend-distributions) and [issuer workbook](https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx) | Primary sponsor | Scheduled December 18 SPY ex and record, January 29, 2027 payment. December 31 is marked potential excise. September actual amount and dates in slice 1. |
| [Costco November 10 issuer release](https://investor.costco.com/news/news-details/2026/Costco-Wholesale-Corporation-Declares-30-Special-Cash-Dividend-and-Reauthorizes-Stock-Repurchase-Program/default.aspx), [Nasdaq COST cash rows](https://api.nasdaq.com/api/quote/COST/dividends?assetclass=stocks) | Primary issuer and exchange | $30 special dividend, November 24 ex and record, December 4 payment. |
| [Microsoft September 15 release supplied by Microsoft](https://www.prnewswire.com/news-releases/microsoft-announces-quarterly-dividend-increase-302879757.html), [Nasdaq MSFT cash rows](https://api.nasdaq.com/api/quote/MSFT/dividends?assetclass=stocks) | Primary issuer release and exchange | $0.98 cash dividend, November 19 ex and record, December 10 payment. |
| [Ondo token list at c2741088](https://raw.githubusercontent.com/ondoprotocol/ondo-global-markets-token-list/c2741088e2a3b323ee8c42bcbf6f010cd7476f86/tokenlist.json) | Primary issuer registry | NVDAon BNB Chain and SPYon Ethereum queue identity. |
| [Chainlink feed directory](https://reference-data-directory.vercel.app/feeds-mainnet.json) and [Ondo feed methodology](https://docs.chain.link/data-feeds/tokenized-equity-feeds/ondo) | Primary feed publisher | Ethereum SPY 24/5, SPYon calculated, SPYon issuer-API and SPYon 24/7 proxies. Total-return formula and role of the multiplier. |
| [Ethereum Blockscout logs](https://eth.blockscout.com/api), [thirdweb Ethereum](https://1.rpc.thirdweb.com) and [thirdweb BNB](https://56.rpc.thirdweb.com) | Primary query results | Address and topic-scoped discovery. dRPC Ethereum served archive state and receipts. Ethereum thirdweb is a 1,000-block fallback. BNB thirdweb served a known update in a 1,000-block range. With BNB PublicNode for block headers and thirdweb for logs and archive calls, a live two-minute window rediscovered the slice 1 AAPL oracle transaction and reproduced 5.30436979 bps. Blockscout and thirdweb returned HTTP 429 for older AAPL discovery probes. |

Coinbase SNDK and all new split records are reconciled through dated issuer/exchange sources and adjacent onchain state. Older Apple readings are independently anchored by the issuer's action times and public state. December dollar comparisons use keyless Nasdaq trading rows and the sponsor workbook as they become available. Local captures retain the source URL and matched row.

## Slice 3 sources

Accessed November 26, 2026. See the [November RHJ results](RESULTS.md#november-rhj-ex-date-checks).

| Source | Type | Claim |
| --- | --- | --- |
| [Robinhood mainnet RPC](https://rpc.mainnet.chain.robinhood.com) and [Pinax archive RPC](https://robinhood.rpc.pinax.network) | Primary deployed chain data via RPC providers | Scoped MSFT and COST logs, successful receipts, linked block headers and adjacent timestamped multiplier calls. Pinned request/response pairs. |
| [Robinhood corporate actions](https://api.robinhood.com/rhj/corporate-actions) and the Costco, Microsoft and Nasdaq dividend sources above | Primary issuer and exchange data | November ex-dates and December payment/process dates. RHJ records show in-progress cash actions with matching gross rates and deployment addresses. Pinned action rows. |
| [Nasdaq MSFT trading rows](https://api.nasdaq.com/api/quote/MSFT/historical?assetclass=stocks&fromdate=2026-11-12&todate=2026-11-18&limit=10) and [Nasdaq COST trading rows](https://api.nasdaq.com/api/quote/COST/historical?assetclass=stocks&fromdate=2026-11-17&todate=2026-11-23&limit=10) | Primary exchange data | November 18 MSFT and November 23 COST closes in USD per underlying share. Basis for gross and conditional net scenarios. |

## Repair sources

Accessed November 26, 2026. The source probes retain the selected issuer and exchange rows, rejection payloads and metadata. The repair manifest verifies the saved evidence.

| Source | Type | Claim |
| --- | --- | --- |
| [SOXX iShares supplement](https://www.ishares.com/us/literature/sai/sai-ishares-trust-3-31.pdf), [Sandisk Oct 29 IR release](https://investor.sandisk.com/news-releases/news-release-details/sandisk-reports-fiscal-first-quarter-2027-financial-results), [Sandisk Nov 19 filing](https://investor.sandisk.com/static-files/91c17135-5e20-4671-820e-736c80b4765c) | Primary issuer and filings | 3:1 and 8:1 documented ratios and November split-adjusted dates. Direct PDF transport for Sandisk was blocked during review. The issuer release and indexed filing corroborate the ratio and date. |
| [Nasdaq Equity 1](https://listingcenter.nasdaq.com/rulebook/nasdaq/rules/Nasdaq%20Equity%201) | Primary exchange rule | Regular hours start at 09:30 ET, with pre-market from 04:00 ET on business days. Venue-specific first active trade times were outside scope. |
| [Ondo registry at c2741088](https://raw.githubusercontent.com/ondoprotocol/ondo-global-markets-token-list/c2741088e2a3b323ee8c42bcbf6f010cd7476f86/tokenlist.json), [BNB oracle](https://bscscan.com/address/0xF4Fd8a1B412633e10527454137A29Db7Aa35F15e#code), [thirdweb](https://56.rpc.thirdweb.com) and [PublicNode headers](https://bsc-rpc.publicnode.com) | Primary issuer and deployed chain evidence | SOXXon and SNDKon BNB registry keys, both update topics, archived block ancestry, applied receipts and pause flags. An exact-range PublicNode control returned no log where thirdweb returned a confirmed event. |
| [xStocks product catalog](https://xstocks.com/products), [COSTx history](https://api.xstocks.fi/api/v2/public/assets/COSTx/multiplier/history?page=0&pageSize=10&network=Ethereum), [SPYx history](https://api.xstocks.fi/api/v2/public/assets/SPYx/multiplier/history?page=0&pageSize=10&network=Ethereum), [MSFTx history](https://api.xstocks.fi/api/v2/public/assets/MSFTx/multiplier/history?page=0&pageSize=10&network=Ethereum) | Primary issuer | Ethereum addresses, Dividend label, case-specific activation and the adjacent SPY history rows. Historical state comes from Ethereum dRPC. |
| [Coinbase MSFTc metadata](https://api.coinbase.com/v1/tokenized-stocks/metadata/MSFTc), [MSFTc prospectus](https://api.coinbase.com/v1/tokenized-stocks/prospectus/MSFTc.pdf), [COSTc query](https://api.coinbase.com/v1/tokenized-stocks/metadata/COSTc) | Primary issuer | MSFTc Base address, stated 30% withholding subject to treaty and 5% gross distribution fee, COSTc 404 with issuer listing message. |
| [Nasdaq SPY ETF close probe](https://api.nasdaq.com/api/quote/SPY/historical?assetclass=etf&fromdate=2026-11-19&todate=2026-11-25&limit=10), [September SPY ETF probe](https://api.nasdaq.com/api/quote/SPY/historical?assetclass=etf&fromdate=2026-09-11&todate=2026-09-17&limit=10) | Primary exchange | November sample confirms ETF query returns close rows. September query returned no rows. December uses the same endpoint at the event’s prior close. |
| [Chainlink Ethereum reference directory](https://reference-data-directory.vercel.app/feeds-mainnet.json) | Primary feed provider | Calculated, Ondo API and 24/7 SPYon proxies list heartbeat 86,400 s and threshold 0.5%. Snapshot describes current settings. |
| [RHJ corporate actions](https://api.robinhood.com/rhj/corporate-actions) | Primary issuer | Process-date range of November 26 public response, scoped to October 29–December 24. |


## Redistribution review

Primary terms checked November 27, 2026 UTC. Scope varies by product and endpoint. The review found no clear grant covering republication of any of the historical source capture bundles. Each bundle remains outside the publication tree, including any source extract inside a report, test fixture, manifest or mixed snapshot.

| Source family | Basis and disposition |
| --- | --- |
| Nasdaq historical prices and dividends | Sections 6 and 11 of the [Nasdaq terms](https://www.nasdaq.com/legal) give limited use rights and restrict copying and distribution. Original Nasdaq price and dividend response rows remain in authorized storage. The report publishes calculated yields, residuals and implied scenario prices. The older AAPL close check links to dated EDGAR disclosures and accepts a reader-supplied close. |
| State Street/SPDR | The [U.S. site terms](https://www.ssga.com/us/en/footer/terms-and-conditions) limit copying and dissemination. The workbook, its selected cells and the schedule extract remain local. The study cites the event date and declared distribution. |
| Backed/xStocks | Section 6 of the [xStocks terms](https://xstocks.fi/documents/xstocks-terms-of-service.pdf) reserves rights in content. The [developer guide](https://docs.xstocks.fi/developers) describes public endpoint access. No republication grant was verified for embedded catalog objects or API history. |
| Ondo | The [Ondo terms](https://docs.ondo.finance/legal/terms-of-service) and [pinned token-list repository](https://github.com/ondoprotocol/ondo-global-markets-token-list/tree/c2741088e2a3b323ee8c42bcbf6f010cd7476f86) establish no verified redistribution grant for the captured registry or API payload. The pinned repository tree lists a README and the token list with no license file. Deployment identifiers are cited for the specific experiments. |
| Coinbase and Base | The [Coinbase developer terms](https://www.coinbase.com/legal/developer-platform/terms-of-service) describe scoped access to the covered developer tools. No grant was verified for historical stock-token REST payloads, embedded announcements or offering documents. The [B20 specification](https://www.base.org/blog/b20-tokenized-stocks-on-base) is cited for the interface. |
| Robinhood/RHJ | Section 5.2 of the [Robinhood Chain Terms](https://docs.robinhood.com/chain/terms-of-service/) restricts copying and distribution of Robinhood materials. [Documented read access](https://docs.robinhood.com/chain/stock-token-apis/) does not establish a capture redistribution grant. |
| Chainlink | The [site terms](https://chain.link/terms), [directory](https://reference-data-directory.vercel.app/feeds-mainnet.json) and [feed methodology](https://docs.chain.link/data-feeds/tokenized-equity-feeds/ondo) did not establish a grant for republication of directory records or sampled feed response bundles. The report gives the derived formula values and discusses freshness. |
| RPC and explorers | The [dRPC terms](https://drpc.org/terms-of-use), [thirdweb terms](https://thirdweb.com/terms), [Allnodes terms](https://www.allnodes.com/terms) and Robinhood Chain terms were checked. No express grant covering the full set of provider envelopes, legacy explorer logs, full receipt-log projections, explorer ABI excerpts or error payloads was established, including Pinax, 1RPC, BNB public endpoints and Blockscout. Direct BscScan terms could not be checked at the mainnet URL. Public request pins and original findings retain only the measured values, identifiers and timing facts relevant to the audit. |
| Issuer/exchange notices and legal documents | The [Apple site terms](https://www.apple.com/legal/internet-services/terms/site.html) limit republication. No redistribution grant was established for the cited issuer notices (Apple, NVIDIA, Costco, Microsoft, Sandisk, iShares), MIAX notices, or filings, terms and prospectuses hosted by issuers or regulators. The repository cites these upstream and summarizes dates, rates and product terms without including documents or duplicating passages. |
| Chart and fonts | The PNG is an original chart drawn from the published analysis. It includes no source imagery or embedded font binaries. [Archivo](https://github.com/Omnibus-Type/Archivo) and [IBM Plex](https://github.com/IBM/plex) are separately available upstream under their own font terms. The originally reviewed font binaries were external inputs. |

The public research files contain original calculations and a narrow set of cited experimental facts, including event dates and amounts, contract identifiers, exact-height state measurements, and block and transaction identities. This follows the distinction between facts and expressive works in [U.S. Copyright Office Circular 33](https://www.copyright.gov/circs/circ33.pdf). That distinction is separate from provider terms and does not confer reuse rights to provider data.

## Original evidence inventory

The access date for these inputs was November 26, 2026. A SHA-256 in this table identifies the **saved repository file**, including projections or combined records, rather than the upstream response bytes. The exact same manifest is available to the importer at [original-sha256.json](../evidence/original-sha256.json). Upstream URLs for the named source groups are in the corresponding slice tables above. Hashes for older changed evidence are listed below.

| Original file relative to the evidence directory | Third-party content or research content | SHA-256 |
| --- | --- | --- |
| `repair/SHA256SUMS` | Original slice inventory and file checksums | `02b0eb01a0263fc150f3635fad81f8117d89bb551fc7999ca9663c58709d29f4` |
| `repair/december-cutoff.json` | November cutoff RPC/Blockscout captures, xStocks state fallback and Nasdaq closes with embedded rows; authored target status and scan scope | `7a84240b1e6e6003a93a592b656ce00479dc930d8f48a48f4d5176ab96596ab8` |
| `repair/december-cutoff.ndjson` | Original computed report with embedded provider/market source fields where present; see the matching snapshot and source tables | `3bd83d89158c371253fa0d4257103a42d52f7c5337d8ff827f603ce58b52eaec` |
| `repair/ondo-splits.json` | BNB Ondo split scans, call/receipt projections and linked pause-state/RPC evidence | `5b72b7eafce8aba5bb84d7b5b4ec59025486d6716d202e3143b24d77d8c0bbff` |
| `repair/source-probes.json` | xStocks embedded catalog and history, Coinbase MSFTc/COSTc metadata/errors and prospectus digest, Chainlink directory records, Nasdaq SPY close probes and pay-date close row, RHJ action catalog, Ondo registry plus Ethereum/BNB RPC control responses | `f04085fa4db45104a49b15f2d5fe14475726a28ffe279130fd27c81a7d5b3936` |
| `repair/spy-xstocks.json` | Ethereum dRPC and Blockscout SPYx state-only and discovery diagnostics | `c0fb51460318a161402d4185af1306cc661077621b00a66173b21d4f7aef08a5` |
| `slice1/SHA256SUMS` | Original slice inventory and file checksums | `c4ef28caae9e86e50d4a43239e65550bd9f5d6fc69a0a2c4eb5c45ae72312302` |
| `slice1/coinbase-aapl-action.json` | Coinbase AAPLc action REST record, with embedded announcements and prose | `4584c00386673658a1c5e954e03e323f7a946c8a4ad6025b7254f38c1f2fb765` |
| `slice1/coinbase-aapl-metadata.json` | Coinbase AAPLc metadata REST including description, image pointer and prospectus reference | `8882ab8a6c8b686226bc3f00c6fec8b1f3d14dfd44821a21dbc3d8a4b03f7901` |
| `slice1/ethereum-explorer-logs.json` | Ethereum Blockscout legacy log query and response | `589a6cbfe95ea9aef76670de48dac2de797e26c1c2c8c8bc4e6a2e3435f69b6d` |
| `slice1/nasdaq-aapl-dividend.json` | Nasdaq AAPL dividend API row | `f64304fb7fa6271a2a1e2090b977bd067a19a5ac49adf2a20d01b08ec975c7d5` |
| `slice1/ondo-api-access.json` | Ondo AAPLon API access probe and error | `0221a824fcd95d377637f4fa957968f933ad11e580ada1ef04bc130665af6a69` |
| `slice1/ondo-oracle-abi.json` | Blockscout Ethereum SyntheticSharesOracle ABI excerpt | `c006f5127c3adcc3f8cae8bc98466c3f2eb74a9d7582f22a6d1760b7a9cd4603` |
| `slice1/ondo-token-list.json` | Pinned Ondo token registry excerpt | `845198bfefcb289b189d4e6e5447edcc860707a0fdbb36370938cf93286fe339` |
| `slice1/robinhood-aapl-action.json` | RHJ AAPL completed cash dividend object | `b40c16c9757edbe1651c20cc5583cffa35139c56a895fd4bc1903ed1d9394097` |
| `slice1/robinhood-aapl-asset.json` | RHJ AAPL asset object with logos, capability, deployment and multiplier metadata | `496bc858f49af54a43454587267d9bf3332c0b7b3aec9e0b08bd5dbd7dbb28e0` |
| `slice1/rpc.json` | Slice 1 RPC requests, sample specs, header and receipt/log projections, call values, slot reads, provider failures | `01d8781fcc9ccb09eeeab102bb66ef2e98cdb40b5a2bd1b37882daed8a5443a3` |
| `slice1/state-street-spy-distribution.json` | State Street workbook cell projection for September SPY | `f379bf826059294c02c08949f834edb008da06ce760aa2c80e2384e3181dad1c` |
| `slice1/xstocks-aapl-catalog.json` | xStocks catalog embedded AAPLx record | `fa14ec6721a78d128bda97aca3903dd1ad63a780a0f2d8fe56fca070d05eca8e` |
| `slice1/xstocks-aapl-history.json` | xStocks Ethereum AAPLx history response | `951362983b4747d15c1069e841041efbc7419d446a02463320aec5a2dfb25ba4` |
| `slice1/xstocks-implementation-abi.json` | Blockscout Ethereum xStocks implementation ABI excerpt | `199338d42d6c66e7db770dcbee73a12db357fa4a1d0870b590b60634c25f30dc` |
| `slice2/SHA256SUMS` | Original slice inventory and file checksums | `c329dc54590819925ed29437bb6d2a2ec093d653913de4f41f7892c307b0a848` |
| `slice2/december-queue.ndjson` | Original computed report with embedded provider/market source fields where present; see the matching snapshot and source tables | `fdd1fa391d2766589a4b79f6a5a90809f0c013d77e125e5ae763798583d0a64f` |
| `slice2/events.json` | Original audit manifest, with seeded Nasdaq Apple closes, illustrative Chainlink underlying price, dated notice facts and authored target specs | `4e189386f9d6f41e31e861bcc6f95933f16ba561ed2218665239a09a8fd2e838` |
| `slice2/historical-results.ndjson` | Original computed report with embedded provider/market source fields where present; see the matching snapshot and source tables | `b2aa89ab0cbea2c25672f691e8c3615504a84a5248f71819e297f3e02e423fcf` |
| `slice2/historical-rpc.json` | Ethereum, BNB, Base and RHJ RPC and Blockscout discovery, headers, receipts, calls and SPY Chainlink round projections | `fed61524b6ae62bfcd40a589252515d8882afa88f1e1073e95dbdba17b886b3a` |
| `slice2/source-rows.json` | Nasdaq four symbols’ cash rows and AAPL close rows, RHJ actions/assets and counts, xStocks embedded catalog and histories, Ondo registry, Chainlink directory, Coinbase metadata/action, State Street schedule extract and linked prospectus checksums | `56984d58b5bf7dbc92813c74241776668b8e407bf59945c90418fb9a9baa6deb` |
| `slice3/SHA256SUMS` | Original slice inventory and file checksums | `0fb4bae89c794a0767ef16ca58dcbbf4041c57f649d569fb8cb9972223672ef6` |
| `slice3/november-rhj-results.ndjson` | Original computed report with embedded provider/market source fields where present; see the matching snapshot and source tables | `3491140941b90f7dd90fc57a47670cce5eab6f4e533bd01b312ee25413493a73` |
| `slice3/november-rhj-rpc.json` | RHJ mainnet and Pinax November cash scans, logs, receipts and state; Nasdaq MSFT/COST market rows | `ca8aaa083fe957c79cacd55641318d6b55fa9e191d6557d14882792ffaa61f9d` |

### Upstream digests recorded at capture

These digests refer to upstream bytes, except for the RHJ digest described after the table. The upstream service may have changed since capture. The slice tables also give the recorded upstream digests for the Apple November release, xStocks multiplier guide, pinned Ondo registry and Apple offering documents. A source or document without a recorded original digest cannot be verified byte for byte. Indexed or access-restricted copies do not establish an archival download.

| Source | SHA-256 |
| --- | --- |
| [State Street workbook](https://www.ssga.com/library-content/products/fund-data/etfs/us/spdr-etf-historical-distributions.xlsx) | `0008b3cc16472d89944e1cf36dced2ec5df5430e07c8731fcf1e38f3dd67774c` |
| [State Street SPY schedule PDF](https://www.ssga.com/library-content/products/fund-data/etfs/us/distribution/SPDR_Dividend_Distribution_Schedule.pdf) | `00c2323062f186ef532bca8be1151d7dd87e6d7f5896cffbf788a925e4b1d8c9` |
| [Coinbase NVDAc prospectus](https://api.coinbase.com/v1/tokenized-stocks/prospectus/NVDAc.pdf) | `95df029ca061916d086273403b8caf25537450687867fc4184a141164e782f54` |
| [Coinbase MSFTc prospectus](https://api.coinbase.com/v1/tokenized-stocks/prospectus/MSFTc.pdf) | `65f49dc1854f3b80d5cb00cb1b38e2f01af8efe17ce2b8672671db14ec47addc` |

The saved RHJ enumeration reports digest `075815f17d3288e2e02a061f750962883bb2fae912e60c389cccd047e5d1d239` for the original capture. The surviving record does not establish the exact serialization used for that digest. [RHJ actions](https://api.robinhood.com/rhj/corporate-actions)

### Superseded capture versions

These digests identify additional versions present in the prior local Git objects. They use the source groups above. Capture notes date the research inputs to November 26, 2026. Each original reviewed commit is a historical identifier only.

| Historical path | Additional SHA-256 |
| --- | --- |
| `evidence/slice2/SHA256SUMS` | `52adcf3bab9429db65d2753f9ef182e0bf1f0028245155db66f7212a18868451` |
| `evidence/slice2/december-queue.ndjson` | `459d25e66c0e921bc2c7f1430d82102fd28329c6bf2040dd975aa3673cd77904` |
| `evidence/slice2/events.json` | `5bf7bdfb7628ae20b76a1eac00e10b93344b21a97f721ce3fab0eff93f8d13f2` |
| `evidence/slice2/historical-results.ndjson` | `be8d29f6f5550eecf73e74c705334009ccaef86295ff0bbac4184d92ef453355` |
| `evidence/slice3/SHA256SUMS` | `b7b9c0a8f5ee1a31414b31ec648149460dd9b3ba453d9c229e9affd8406c5468` |
| `evidence/slice3/november-rhj-results.ndjson` | `c14b49248bb5f6f62a9e8ed80b20f490889fee1e4c4f25a7e4065ee5d1a8ccde` |


## Fetch and replay

A clean checkout ships a capture plan, independently checkable calculations and exact RPC requests for the 26 measured deployment rows. Run `python3 scripts/verify_results.py` to check multiplier arithmetic, split exactness and timing from those outputs. Use `--live TARGET` to re-read that row's historical calls and headers, and its receipt or pause boundary where available. It saves a matched fresh response under ignored `data/fresh/`. This live check covers the chain evidence only. Run `python3 scripts/dividend_scenarios.py` to regenerate the derived sensitivity table. Add `--live-close COST-2026-11-24` to refetch an exact close and compare its derived gross yield. Other valid keys are listed by `--help`. Use [dated EDGAR corroboration](#apple-close-corroboration) to recheck the three older Apple yields when the live endpoint lacks the target date. Check issuer evidence separately against the dated citations. Exact historical state may be unavailable on public endpoints.

Where provider terms allow direct downloading, fetch one cited source into ignored storage. For example, the pinned Ondo registry can be requested by commit and compared with its recorded digest:

```bash
python3 scripts/fetch_evidence.py fetch \
  'https://raw.githubusercontent.com/ondoprotocol/ondo-global-markets-token-list/c2741088e2a3b323ee8c42bcbf6f010cd7476f86/tokenlist.json' \
  ondo-tokenlist.json --sha256 8dfddd09b29d8529ead98ad6bd34fa1786e083af508898ac4f929bc10d8c141c
```

A fetch without `--sha256` records the digest of the new bytes. It gives no evidence of identity to an original. Use a provider-authorized source for market data and workbook inputs. A 403, 429, changed response or missing historical page remains an unavailable exact input. There is no public archive in this repository for those inputs. Fresh requests may have different envelopes or results.

If you already have authorized access to the original captures, supply the original evidence directory itself (containing `slice1/`, `slice2/`, `slice3/` and `repair/`). The importer checks every original file before building the ignored cache. It never writes new bytes over an existing cache.

```bash
python3 scripts/fetch_evidence.py materialize /path/to/original/evidence
for section in data/evidence/*; do
  (cd "$section" && sha256sum -c SHA256SUMS)
done
python3 -m unittest discover -s tests -v
python3 scripts/replay.py
python3 scripts/audit.py replay | cmp data/evidence/slice2/historical-results.ndjson -
python3 scripts/audit.py replay --group december | cmp data/evidence/slice2/december-queue.ndjson -
python3 scripts/audit.py replay --snapshot data/evidence/slice3/november-rhj-rpc.json |
  cmp data/evidence/slice3/november-rhj-results.ndjson -
python3 scripts/audit.py replay --snapshot data/evidence/repair/december-cutoff.json |
  cmp data/evidence/repair/december-cutoff.ndjson -
```

Use Bash with `set -o pipefail` for the piped checks. With an original cache, the replay uses the original event manifest and full comparator inputs. The public report fields are a reduced export and have different file hashes. December discovery works with the public plan and writes a new snapshot. See [Run it](../README.md#run-it).

### Expanded xStocks replay

Check the committed earlier-2026 measurements with `python3 scripts/verify_results.py` and rebuild the 13-event yield comparison with `python3 scripts/dividend_scenarios.py --expanded`. To replay the raw capture, run `python3 scripts/audit.py replay --group earlier_2026 --snapshot PATH` with an earlier-2026 capture bundle. The raw bundle is local.
