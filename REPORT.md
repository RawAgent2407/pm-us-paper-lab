# Paper lab report

runs=70  total_minutes=23125 (~385.4 h)  trades_seen=1559121  price-convention in/inverted=1550743/362

stops: {'time': 70} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 12126 | 25023 | -638.004 | -2.55 | [-725.01, -553.23] | - | - | 26 |
| no_live | 3775 | 6644 | -212.253 | -3.19 | [-245.49, -180.01] | +425.751 [+341.133, +513.049] | BETTER | 6 |
| active_only | 21682 | 67452 | +50.473 | +0.07 | [-155.87, +281.57] | +688.477 [+497.750, +909.437] | BETTER | 23 |
| no_live_active | 2796 | 5018 | -60.578 | -1.21 | [-100.80, -17.77] | +577.426 [+482.826, +672.751] | BETTER | 11 |

units (run x market with activity) = 3360. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
