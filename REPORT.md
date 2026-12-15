# Paper lab report

runs=4  total_minutes=1015 (~16.9 h)  trades_seen=66945  price-convention in/inverted=66587/4

stops: {'time': 4} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 742 | 1567 | -17.992 | -1.15 | [-25.02, -10.96] | - | - | 0 |
| no_live | 132 | 337 | -7.446 | -2.21 | [-13.20, -1.96] | +10.546 [+3.689, +17.164] | BETTER | 0 |
| active_only | 1490 | 4402 | -22.024 | -0.50 | [-47.62, +0.34] | -4.032 [-33.901, +20.865] | INCONCLUSIVE | 2 |
| no_live_active | 119 | 313 | +2.139 | +0.68 | [-5.32, +11.72] | +20.131 [+9.772, +31.368] | BETTER | 0 |

units (run x market with activity) = 164. 

Worst markets for the best-total arm:
  opdc-trump-resig-2027-12-31: -1.739
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  tec-nfl-dpoy-2027-02-11-w-frewar: -0.205
  aimrc-code1-2026-12-31-openai: -0.147
  tac-oscars-03-14-2027-bestpic-youcan: -0.105

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
