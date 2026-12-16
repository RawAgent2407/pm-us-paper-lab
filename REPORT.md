# Paper lab report

runs=9  total_minutes=2690 (~44.8 h)  trades_seen=114276  price-convention in/inverted=113463/24

stops: {'time': 9} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 1693 | 3246 | -57.419 | -1.77 | [-69.38, -45.30] | - | - | 1 |
| no_live | 476 | 664 | -22.064 | -3.32 | [-29.76, -14.73] | +35.356 [+23.387, +47.077] | BETTER | 0 |
| active_only | 2150 | 6087 | -49.439 | -0.81 | [-86.76, -16.19] | +7.980 [-33.123, +43.831] | INCONCLUSIVE | 4 |
| no_live_active | 342 | 620 | -13.905 | -2.24 | [-36.66, +3.58] | +43.514 [+18.232, +64.623] | BETTER | 1 |

units (run x market with activity) = 398. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -11.064
  aimrc-company1-2026-12-31-anthro: -4.571
  opdc-trump-resig-2027-12-31: -1.739
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  aimrc-company1-2026-12-31-openai: -0.816

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
