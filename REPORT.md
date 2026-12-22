# Paper lab report

runs=36  total_minutes=11735 (~195.6 h)  trades_seen=757036  price-convention in/inverted=752530/203

stops: {'time': 36} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 6616 | 13346 | -267.784 | -2.01 | [-322.46, -213.25] | - | - | 11 |
| no_live | 2078 | 3416 | -102.160 | -2.99 | [-128.88, -78.58] | +165.623 [+109.727, +219.949] | BETTER | 4 |
| active_only | 11932 | 36690 | +22.809 | +0.06 | [-90.55, +155.00] | +290.593 [+177.949, +420.847] | BETTER | 11 |
| no_live_active | 1667 | 2849 | -23.482 | -0.82 | [-58.41, +14.56] | +244.302 [+179.027, +306.609] | BETTER | 5 |

units (run x market with activity) = 1735. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-atp-leoros-loamas-2026-12-14: -9.614

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
