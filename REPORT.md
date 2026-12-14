# Paper lab report

runs=1  total_minutes=10 (~0.2 h)  trades_seen=25  price-convention in/inverted=24/0

stops: {'time': 1} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 0 | 0 | +0.000 | +0.00 | [+0.00, +0.00] | - | - | 0 |
| no_live | 0 | 0 | +0.000 | +0.00 | [+0.00, +0.00] | +0.000 [+0.000, +0.000] | INCONCLUSIVE | 0 |
| active_only | 0 | 0 | +0.000 | +0.00 | [+0.00, +0.00] | +0.000 [+0.000, +0.000] | INCONCLUSIVE | 0 |
| no_live_active | 0 | 0 | +0.000 | +0.00 | [+0.00, +0.00] | +0.000 [+0.000, +0.000] | INCONCLUSIVE | 0 |

units (run x market with activity) = 0. **Too few units (<100) to trust any verdict.**

Worst markets for the best-total arm:

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
