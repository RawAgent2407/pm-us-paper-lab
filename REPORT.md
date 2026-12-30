# Paper lab report

runs=67  total_minutes=22120 (~368.7 h)  trades_seen=1499867  price-convention in/inverted=1491739/362

stops: {'time': 67} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 11843 | 24428 | -614.505 | -2.52 | [-701.32, -531.48] | - | - | 25 |
| no_live | 3620 | 6361 | -202.166 | -3.18 | [-234.37, -172.45] | +412.339 [+329.379, +494.712] | BETTER | 6 |
| active_only | 21518 | 66989 | +73.669 | +0.11 | [-129.70, +299.36] | +688.174 [+492.517, +910.110] | BETTER | 21 |
| no_live_active | 2714 | 4855 | -61.407 | -1.26 | [-102.36, -19.83] | +553.097 [+459.539, +647.050] | BETTER | 10 |

units (run x market with activity) = 3240. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
