# Paper lab report

runs=68  total_minutes=22455 (~374.2 h)  trades_seen=1554216  price-convention in/inverted=1545964/362

stops: {'time': 68} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 11969 | 24754 | -622.153 | -2.51 | [-710.88, -537.73] | - | - | 25 |
| no_live | 3678 | 6484 | -205.537 | -3.17 | [-237.19, -174.96] | +416.616 [+332.682, +502.056] | BETTER | 6 |
| active_only | 21611 | 67326 | +48.806 | +0.07 | [-158.94, +278.51] | +670.958 [+477.613, +894.443] | BETTER | 22 |
| no_live_active | 2762 | 4934 | -60.951 | -1.24 | [-101.41, -19.66] | +561.202 [+467.949, +656.641] | BETTER | 10 |

units (run x market with activity) = 3287. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
