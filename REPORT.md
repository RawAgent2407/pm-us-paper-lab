# Paper lab report

runs=46  total_minutes=15085 (~251.4 h)  trades_seen=901416  price-convention in/inverted=896068/224

stops: {'time': 46} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 7818 | 15922 | -373.919 | -2.35 | [-437.25, -310.67] | - | - | 14 |
| no_live | 2504 | 4253 | -136.390 | -3.21 | [-164.71, -109.36] | +237.529 [+175.118, +303.507] | BETTER | 4 |
| active_only | 15099 | 48398 | +40.880 | +0.08 | [-118.33, +231.15] | +414.799 [+255.988, +601.031] | BETTER | 15 |
| no_live_active | 1931 | 3500 | -30.722 | -0.88 | [-66.38, +6.22] | +343.197 [+271.918, +416.612] | BETTER | 5 |

units (run x market with activity) = 2198. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
