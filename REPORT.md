# Paper lab report

runs=52  total_minutes=17095 (~284.9 h)  trades_seen=1150161  price-convention in/inverted=1144141/271

stops: {'time': 52} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 8959 | 18412 | -431.639 | -2.34 | [-500.28, -365.02] | - | - | 17 |
| no_live | 2792 | 4753 | -155.163 | -3.26 | [-184.29, -127.83] | +276.476 [+213.632, +345.065] | BETTER | 5 |
| active_only | 18364 | 58794 | +136.172 | +0.23 | [-53.16, +342.94] | +567.811 [+381.183, +775.698] | BETTER | 16 |
| no_live_active | 2076 | 3799 | -35.805 | -0.94 | [-72.86, +4.01] | +395.834 [+321.918, +472.504] | BETTER | 7 |

units (run x market with activity) = 2474. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
