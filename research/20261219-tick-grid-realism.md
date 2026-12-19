# Tick-grid realism: sim quotes 0.001 inside a 0.01-tick book
Priority 1 (realism check; can only REMOVE phantom P&L, adds no alpha). Status: UNTESTED. Evidence on rec is measured; venue tick rules are UNVERIFIED.
## Finding (measured on last 6 rec files, 57,780 bid/ask rows)
- 67% of rows have both bid and ask on a 0.01 grid; 33% are finer (0.005 / 0.0025 / 0.015 / 0.025 spreads appear). Most common spreads: 0.01 (18%), 0.02 (12%), 0.03, then 0.005, 0.0025.
- strategy() quotes bid+0.001 / ask-0.001. On a 0.01-tick market that price is not placeable: the real choices are JOIN the bid (back of queue) or improve by a whole tick. In a 1-tick-wide market (spread 0.01) there is no inside price at all, yet min_spread 0.008 passes it.
- Fill rule (print at/below our price fills us, no queue credit) therefore credits fills the venue would not give: a print AT the bid fills our phantom bid+0.001 order though real queue is ahead.
## Sources
- https://docs.polymarket.com/changelog.md (snippet: 2026-07-02 World Cup moneyline/spread/total markets moved to 0.0025 tick; "applies only to those markets"; default tick example 0.01 in tick-size endpoint https://docs.polymarket.com/api-reference/market-data/get-tick-size.md). Global docs, not confirmed for US. docs hosts not fetchable here.
- CFTC filing, min tick between 0.001 and 0.01: https://www.cftc.gov/filings/orgrules/rules09222628812.pdf (different contract; snippet only).
## Spec (Analyst, replay/engine option, default OFF)
- Param `tick_mode`: "off" (default, current behaviour) | "grid".
- Per-market tick = largest of {0.01, 0.005, 0.0025} such that >=99% of that market's observed bid/ask in the run lie on the grid (infer from rec; recompute per market per run). Fall back 0.01.
- Under "grid": buy price = bid + tick only if (ask-bid) >= 3*tick, else JOIN at bid; sell likewise at ask or ask - tick. Joined orders get NO queue credit: fill only on prints strictly through our price (print < bid for a buy at bid; > ask for sell at ask). Improved orders fill as now (print <= our price).
- Also add `min_spread_ticks` {2,3} (spread measured in ticks, replaces min_spread when >0).
- Report: pooled P&L per arm, off vs grid, same recordings. Pay attention to fill counts and fee.
## Expected effect
Lower fill counts, likely lower gross P&L for every arm (sim optimism removed). If champion/active_only P&L survives "grid" it is more credible; if it flips sign it was a sim artifact. Not a profit idea; it is a validity gate before any promotion.
## Risks
Tick inference noisy on thin markets (use >=200 rows else default 0.01). Venue queue rules unknown (price-time presumed).
