# Paper lab report

runs=51  total_minutes=16760 (~279.3 h)  trades_seen=1144885  price-convention in/inverted=1139069/251

stops: {'time': 51} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 8750 | 17620 | -417.114 | -2.37 | [-482.61, -354.68] | - | - | 16 |
| no_live | 2761 | 4695 | -151.821 | -3.23 | [-181.34, -123.59] | +265.293 [+206.624, +330.431] | BETTER | 5 |
| active_only | 18195 | 58082 | +146.692 | +0.25 | [-42.99, +361.44] | +563.806 [+380.780, +771.229] | BETTER | 15 |
| no_live_active | 2062 | 3750 | -33.562 | -0.89 | [-71.06, +5.56] | +383.553 [+314.662, +457.941] | BETTER | 7 |

units (run x market with activity) = 2449. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
