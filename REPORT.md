# Paper lab report

runs=14  total_minutes=4365 (~72.8 h)  trades_seen=154347  price-convention in/inverted=153197/30

stops: {'time': 14} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 2544 | 4995 | -78.652 | -1.57 | [-95.61, -61.66] | - | - | 2 |
| no_live | 830 | 1213 | -29.950 | -2.47 | [-41.51, -18.96] | +48.702 [+31.359, +65.890] | BETTER | 1 |
| active_only | 5222 | 15966 | -22.070 | -0.14 | [-84.59, +57.35] | +56.583 [-5.021, +132.607] | INCONCLUSIVE | 5 |
| no_live_active | 694 | 1117 | -14.665 | -1.31 | [-42.04, +12.82] | +63.987 [+31.565, +96.363] | BETTER | 2 |

units (run x market with activity) = 613. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -14.832
  aimrc-company1-2026-12-31-anthro: -5.003
  tec-nfl-dpoy-2027-02-11-w-wiland: -1.764
  opdc-trump-resig-2027-12-31: -1.739
  aimc-anthropic-claude-6-2027-03-31: -1.717

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
