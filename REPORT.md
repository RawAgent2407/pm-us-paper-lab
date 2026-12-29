# Paper lab report

runs=66  total_minutes=21785 (~363.1 h)  trades_seen=1465238  price-convention in/inverted=1457211/360

stops: {'time': 66} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 11683 | 24056 | -609.904 | -2.54 | [-700.20, -525.15] | - | - | 25 |
| no_live | 3564 | 6229 | -200.739 | -3.22 | [-231.85, -170.79] | +409.165 [+324.635, +494.985] | BETTER | 6 |
| active_only | 20683 | 64589 | +60.038 | +0.09 | [-139.01, +281.53] | +669.942 [+483.142, +887.572] | BETTER | 21 |
| no_live_active | 2642 | 4723 | -61.258 | -1.30 | [-102.10, -19.35] | +548.646 [+454.132, +645.004] | BETTER | 10 |

units (run x market with activity) = 3177. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.064
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
