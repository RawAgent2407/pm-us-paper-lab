# Paper lab report

runs=47  total_minutes=15420 (~257.0 h)  trades_seen=933116  price-convention in/inverted=927662/228

stops: {'time': 47} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 8019 | 16331 | -380.053 | -2.33 | [-445.74, -316.60] | - | - | 14 |
| no_live | 2549 | 4329 | -140.649 | -3.25 | [-169.29, -112.80] | +239.405 [+176.960, +307.130] | BETTER | 4 |
| active_only | 15742 | 50511 | +62.391 | +0.12 | [-102.77, +255.43] | +442.445 [+279.441, +634.167] | BETTER | 15 |
| no_live_active | 1951 | 3533 | -31.537 | -0.89 | [-67.73, +5.39] | +348.516 [+275.702, +420.219] | BETTER | 5 |

units (run x market with activity) = 2244. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
