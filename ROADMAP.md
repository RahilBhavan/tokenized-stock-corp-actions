# Roadmap: Tokenized-stock corporate-action audit

Updated 2026-11-28 after the round-five repair. Effort: S up to 3 days, M 1–2 weeks, L 3+ weeks.

**Current state.** A 2026 sample across xStocks, Ondo Global Markets, Coinbase B20 and Robinhood Jersey. Every sampled split landed on its ex-date at the declared ratio. Dividends landed the evening before ex-date on three issuers and on pay day for Coinbase. Ondo BNB oracle pauses span the 09:30 open. Independent review round 5 scored 9/10 at `5a93b09`. Its agent-owned gaps (source-close evidence column and test, answer line covering magnitude, stale counts) are repaired and await a round-six review. Open and not agent-owned: the December capture and Rahil's post and design decisions.

**The bar.** Issuers publish their own corporate-action policies. RWA.xyz tracks tokenized stocks as assets ([platform overview](https://app.rwa.xyz/platform-overview), accessed 2026-11-28). **No public scoreboard was found** that measures, per issuer and per event, whether the token's multiplier matched the underlying action and when. Holders care about that, and an exchange listing these tokens has to check it.

## Single change that most raises the ceiling

Turn the sample into an **event-driven fidelity scoreboard**: for every split and dividend on the underlying stocks, measure each issuer's multiplier change (ratio error and timing relative to ex-date and pay date) and publish a running per-issuer table. A November snapshot becomes a record of how each issuer actually behaves.

## Ranked features

| # | Feature | Impact | Effort | Needs |
|---|---|---|---|---|
| 1 | One-sentence answer; kill the timing mutants; one STATE next action. **Done** (rounds 4 and 5) | 3 | S | No |
| 2 | Per-event measurement from an event list | 5 | M | **Event calendar source**: free (SEC filings, issuer IR, exchange notices) is slow to assemble; a paid corporate-actions feed needs Rahil |
| 3 | Coverage of every listed token per issuer and chain | 4 | M | Some chains may need a paid archive RPC: flag |
| 4 | Pause-window monitor around market opens | 4 | S–M | Rahil approves any scheduled run |
| 5 | Withholding transparency table (implied rate vs stated policy) | 3 | S–M | Rahil, if asking issuers to confirm |
| 6 | Public scoreboard page and CSV | 4 | S–M | Rahil approves publishing |

1. **Close the gaps (done).** *Proof:* new boundary tests fail when the 10-minute Ondo lead is removed. The README opens with one sentence a non-specialist can read in 10 seconds.
2. **Per-event measurement.** *Build:* `measure_event(ticker, action, ex_date)` returns, for every deployment, the block, the ET timestamp, the ratio error and the lag. *Proof:* it reproduces every November result from pins, and a planted wrong ratio on a fork is flagged.
3. **Coverage.** *Proof:* a coverage table by issuer, token and chain, with uncovered tokens named.
4. **Pause monitor.** *Proof:* replay finds both known Ondo BNB pauses with their exact durations, and it reports pause start and end against 09:30 ET.
5. **Withholding.** Implied withholding per dividend against each issuer's stated policy, with the 70% xStocks pattern and its exceptions. Mark this as inference.
6. **Scoreboard.** Values equal the CSV, with no third-party requests and a method version shown.

## Non-goals

No claims of issuer wrongdoing or legal non-compliance, and no trading signals around adjustments. Treat dividend tax treatment as stated policy versus observed numbers, never as tax advice.
