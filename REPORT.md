# Paper lab report

runs=33  total_minutes=10730 (~178.8 h)  trades_seen=698347  price-convention in/inverted=694270/192

stops: {'time': 33} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 6096 | 12323 | -233.975 | -1.90 | [-281.11, -182.29] | - | - | 10 |
| no_live | 1940 | 3153 | -92.356 | -2.93 | [-117.89, -68.58] | +141.619 [+89.547, +189.377] | BETTER | 4 |
| active_only | 11649 | 36014 | +41.022 | +0.11 | [-66.45, +172.79] | +274.996 [+160.761, +405.936] | BETTER | 10 |
| no_live_active | 1537 | 2608 | -15.370 | -0.59 | [-50.77, +22.21] | +218.605 [+156.404, +277.027] | BETTER | 5 |

units (run x market with activity) = 1592. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-atp-leoros-loamas-2026-12-14: -9.614
  asc-nfl-den-lv-2026-12-20-neg-6pt5: -6.567

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
