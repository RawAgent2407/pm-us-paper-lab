# Paper lab report

runs=28  total_minutes=9055 (~150.9 h)  trades_seen=582838  price-convention in/inverted=579214/187

stops: {'time': 28} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 4945 | 10073 | -196.590 | -1.95 | [-240.57, -148.78] | - | - | 9 |
| no_live | 1643 | 2635 | -66.531 | -2.52 | [-87.25, -47.19] | +130.059 [+81.352, +175.191] | BETTER | 3 |
| active_only | 10298 | 32288 | +70.985 | +0.22 | [-33.79, +197.72] | +267.575 [+157.312, +391.378] | BETTER | 8 |
| no_live_active | 1311 | 2156 | -9.091 | -0.42 | [-38.86, +21.80] | +187.499 [+128.134, +240.425] | BETTER | 3 |

units (run x market with activity) = 1323. 

Worst markets for the best-total arm:
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
