# Post-fill markout diagnostic (measurement, not a strategy)
Priority 1 for DECISION QUALITY: tells which of the filter ideas can possibly help. Status: UNTESTED.
## Idea
For every simulated BUY fill, compute mid (or bid) change at +10s, +60s, +10min, +1h and at flatten; split by price bucket, category prefix, spread width, time-to-event, and whether a sell-aggressor flow was one-sided. Gross P&L = spread capture - adverse drift; fee drag already known to exceed the total loss (NOTES 12-15), so we need to know if gross edge is spread capture or noise.
## Sources
- Independent Polymarket note computing maker markouts vs next trade at 10s/1m/10m (blog, informal, unverified; snippet only): https://avdheshcharjan.github.io/notes/polymarket-mm.html
- Markout methodology (standard): Glosten-Milgrom / Kyle lambda adapted to prediction markets in Bartlett & O'Hara above.
## Spec
- New script research-owned or analyst-owned `markout.py` over rec/*.jsonl.gz using replay of the champion arm; log fill events (t, slug, price, qty) then look up the next 'b' row at/after t+h. Output table: mean markout (ticks) and fill count per bucket with 90% bootstrap CI clustered by market.
- Bucket keys: bid price band, spread ticks, slug prefix, hours-to-event (rec meta), prior-60s signed flow.
- Decision rule for later specs: a filter is worth an arm only if its bucket has mean markout < -fee_per_contract with CI excluding 0 and >=30 fills.
- Expected effect: none on P&L itself; prevents testing ideas that cannot pay for themselves.
