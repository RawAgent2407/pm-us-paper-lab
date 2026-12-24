# Paper lab report

runs=45  total_minutes=14750 (~245.8 h)  trades_seen=860140  price-convention in/inverted=854913/215

stops: {'time': 45} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 7722 | 15750 | -363.226 | -2.31 | [-426.86, -301.74] | - | - | 13 |
| no_live | 2454 | 4165 | -130.370 | -3.13 | [-158.51, -103.09] | +232.856 [+171.342, +298.863] | BETTER | 4 |
| active_only | 13775 | 43046 | -37.112 | -0.09 | [-156.66, +90.63] | +326.114 [+207.814, +452.035] | BETTER | 15 |
| no_live_active | 1917 | 3468 | -30.936 | -0.89 | [-66.77, +6.64] | +332.291 [+263.336, +404.623] | BETTER | 5 |

units (run x market with activity) = 2144. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -21.424
  aimrc-company1-2026-12-31-anthro: -9.916
  tec-nfl-oroy-2027-02-11-w-joncol: -5.652
  tec-nfl-dpoy-2027-02-11-w-frewar: -4.197
  tec-nfl-dpoy-2027-02-11-w-wiland: -3.896

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
