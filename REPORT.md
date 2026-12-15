# Paper lab report

runs=6  total_minutes=1685 (~28.1 h)  trades_seen=74074  price-convention in/inverted=73624/10

stops: {'time': 6} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 1153 | 2440 | -30.309 | -1.24 | [-39.78, -21.26] | - | - | 0 |
| no_live | 272 | 406 | -9.989 | -2.46 | [-16.20, -4.47] | +20.320 [+11.480, +29.727] | BETTER | 0 |
| active_only | 1888 | 5587 | -22.957 | -0.41 | [-47.96, +0.02] | +7.352 [-21.639, +33.899] | INCONCLUSIVE | 2 |
| no_live_active | 127 | 322 | +1.625 | +0.50 | [-5.94, +11.33] | +31.934 [+20.465, +44.701] | BETTER | 0 |

units (run x market with activity) = 235. 

Worst markets for the best-total arm:
  opdc-trump-resig-2027-12-31: -1.739
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  tec-nfl-dpoy-2027-02-11-w-frewar: -0.537
  tac-oscars-03-14-2027-bestpic-youcan: -0.288
  aimrc-code1-2026-12-31-openai: -0.147

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
