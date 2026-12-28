# Paper lab report

runs=62  total_minutes=20445 (~340.8 h)  trades_seen=1421192  price-convention in/inverted=1413532/346

stops: {'time': 62} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 11116 | 22999 | -574.075 | -2.50 | [-661.48, -491.66] | - | - | 23 |
| no_live | 3338 | 5787 | -193.513 | -3.34 | [-223.57, -163.18] | +380.562 [+298.446, +466.558] | BETTER | 6 |
| active_only | 20284 | 63641 | +60.872 | +0.10 | [-141.40, +289.63] | +634.948 [+453.804, +854.144] | BETTER | 20 |
| no_live_active | 2436 | 4329 | -56.523 | -1.31 | [-97.62, -15.05] | +517.553 [+424.398, +613.549] | BETTER | 9 |

units (run x market with activity) = 2982. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  aimrc-company1-2026-12-31-google: -15.926
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
