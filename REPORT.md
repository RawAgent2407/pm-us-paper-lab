# Paper lab report

runs=32  total_minutes=10395 (~173.2 h)  trades_seen=691761  price-convention in/inverted=687765/190

stops: {'time': 32} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 5747 | 11762 | -226.422 | -1.93 | [-274.56, -174.40] | - | - | 10 |
| no_live | 1838 | 2927 | -89.776 | -3.07 | [-114.67, -65.70] | +136.647 [+85.672, +185.092] | BETTER | 4 |
| active_only | 11298 | 35310 | +47.408 | +0.13 | [-62.73, +171.15] | +273.830 [+155.186, +395.279] | BETTER | 9 |
| no_live_active | 1443 | 2331 | -14.331 | -0.61 | [-50.22, +22.10] | +212.091 [+149.038, +271.431] | BETTER | 4 |

units (run x market with activity) = 1539. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-atp-leoros-loamas-2026-12-14: -9.614
  asc-nfl-den-lv-2026-12-20-neg-6pt5: -6.567

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
