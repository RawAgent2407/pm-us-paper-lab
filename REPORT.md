# Paper lab report

runs=5  total_minutes=1350 (~22.5 h)  trades_seen=70274  price-convention in/inverted=69890/10

stops: {'time': 5} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 983 | 2296 | -22.338 | -0.97 | [-29.32, -14.55] | - | - | 0 |
| no_live | 144 | 363 | -8.391 | -2.31 | [-14.29, -2.97] | +13.948 [+6.504, +21.053] | BETTER | 0 |
| active_only | 1833 | 5544 | -20.751 | -0.37 | [-45.75, +2.11] | +1.587 [-27.182, +27.274] | INCONCLUSIVE | 2 |
| no_live_active | 120 | 317 | +1.957 | +0.62 | [-5.61, +12.02] | +24.295 [+13.647, +35.718] | BETTER | 0 |

units (run x market with activity) = 192. 

Worst markets for the best-total arm:
  opdc-trump-resig-2027-12-31: -1.739
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  tac-oscars-03-14-2027-bestpic-youcan: -0.288
  tec-nfl-dpoy-2027-02-11-w-frewar: -0.205
  aimrc-code1-2026-12-31-openai: -0.147

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
