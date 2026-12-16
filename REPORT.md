# Paper lab report

runs=7  total_minutes=2020 (~33.7 h)  trades_seen=78307  price-convention in/inverted=77789/10

stops: {'time': 7} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 1340 | 2709 | -38.587 | -1.42 | [-47.89, -29.44] | - | - | 0 |
| no_live | 332 | 515 | -13.590 | -2.64 | [-20.13, -7.62] | +24.997 [+16.060, +34.191] | BETTER | 0 |
| active_only | 1937 | 5635 | -30.404 | -0.54 | [-58.78, -5.90] | +8.183 [-23.194, +35.611] | INCONCLUSIVE | 3 |
| no_live_active | 134 | 338 | -8.365 | -2.48 | [-29.05, +7.25] | +30.222 [+7.938, +48.891] | BETTER | 1 |

units (run x market with activity) = 300. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -9.931
  opdc-trump-resig-2027-12-31: -1.739
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  tec-nfl-dpoy-2027-02-11-w-frewar: -0.537
  tac-oscars-03-14-2027-bestpic-youcan: -0.288

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
