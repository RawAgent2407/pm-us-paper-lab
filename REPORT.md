# Paper lab report

runs=69  total_minutes=22790 (~379.8 h)  trades_seen=1555364  price-convention in/inverted=1547068/362

stops: {'time': 69} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 12039 | 24877 | -628.605 | -2.53 | [-717.87, -545.97] | - | - | 25 |
| no_live | 3723 | 6552 | -207.418 | -3.17 | [-239.14, -177.71] | +421.187 [+339.897, +503.449] | BETTER | 6 |
| active_only | 21633 | 67352 | +48.472 | +0.07 | [-154.59, +277.43] | +677.077 [+483.562, +899.351] | BETTER | 22 |
| no_live_active | 2775 | 4955 | -60.905 | -1.23 | [-101.95, -18.65] | +567.700 [+474.738, +661.619] | BETTER | 10 |

units (run x market with activity) = 3319. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
