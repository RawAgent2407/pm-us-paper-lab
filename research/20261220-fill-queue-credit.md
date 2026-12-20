# Fill-queue credit haircut: how much of the winners' P&L is prints AT our price?
Priority 1 (validity gate, simpler than tick-grid-realism and runnable first). Status: UNTESTED. Adds no alpha; can only remove phantom P&L.
## Finding (measured by Researcher, 2026-12-20, all rec/*.jsonl.gz readable portions, 529,246 trade prints, each compared with the last bid/ask row of its market)
- 237,917 prints (45.0%) have price <= bid+0.001, i.e. would fill a sim buy at bid+0.001 (Paper.on_trade fills when price <= o.price).
- Only 19,140 prints (3.6%) are strictly BELOW the bid. So ~92% of buy-side fill opportunities are prints AT the bid, where the real queue (price-time priority) stands ahead of us unless we truly improve the price by a real tick.
- Prints that look inverted (priced as the NO side): 146 only (0.03%); the price-convention is not a phantom-fill source. Good: that risk is ruled out.
- Caveat: rec trade rows have no side; "at bid" may be a seller hitting the bid or a stale snapshot. Script: scratchpad inv.py logic = last 'b' row per slug, compare 'p' with b/a.
## Sources
Mechanism only (price-time queue); same venue-rule caveat as tick-grid-realism (docs not fetchable here; tick unverified for US). Backtest-realism literature on queue position is generic, not Polymarket-specific.
## Spec (Analyst; engine option, default OFF; replay only)
- Param `queue_credit` default 1.0 (= current behaviour). In Paper.on_trade, for a print with price == o.price rounded to 0.01 grid-equivalent of "at our level" use take = min(o.qty, qty * queue_credit); prints strictly through our price (price < o.price - 0.0015 for buys / > for sells) keep full credit.
- Variants: queue_credit in {0.5, 0.25, 0.0} (0.0 = fills only on strict-through prints and snapshot crosses; worst case).
- Grid on arms: base, active_only, champion, no_live_active (mm arms). x_fav* are taker, unaffected.
- Report pooled TRAIN/TEST (50/50 by run) P&L, fills and worst run per variant; paired vs queue_credit=1 with CI90.
## Expected effect
Fill counts fall ~2x at 0.5 and much more at 0.0. If active_only stays positive at 0.25-0.5 its edge is credible; if it flips at 0.5 the +$ is sim optimism and the Manager should stop weighting it. Honest prior: gross edge shrinks; fees shrink with it (fees are on flatten only).
## Risks
Crude (no sizes in rec). Not a model of the true queue. Do NOT tune the credit to maximise P&L; report the whole curve.
