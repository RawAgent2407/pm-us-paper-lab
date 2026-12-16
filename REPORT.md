# Paper lab report

runs=8  total_minutes=2355 (~39.2 h)  trades_seen=109495  price-convention in/inverted=108730/24

stops: {'time': 8} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 1592 | 3100 | -50.109 | -1.62 | [-61.42, -38.98] | - | - | 1 |
| no_live | 427 | 600 | -17.717 | -2.95 | [-24.34, -10.98] | +32.392 [+21.213, +43.642] | BETTER | 0 |
| active_only | 2077 | 5980 | -48.011 | -0.80 | [-86.83, -14.73] | +2.098 [-38.693, +37.080] | INCONCLUSIVE | 4 |
| no_live_active | 254 | 516 | -8.897 | -1.72 | [-29.92, +7.31] | +41.211 [+17.252, +60.419] | BETTER | 1 |

units (run x market with activity) = 359. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -9.612
  opdc-trump-resig-2027-12-31: -1.739
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  aimrc-company1-2026-12-31-anthro: -0.664
  tec-nfl-dpoy-2027-02-11-w-frewar: -0.537

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
