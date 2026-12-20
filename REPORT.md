# Paper lab report

runs=24  total_minutes=7715 (~128.6 h)  trades_seen=387917  price-convention in/inverted=384900/125

stops: {'time': 24} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 4276 | 8842 | -172.523 | -1.95 | [-217.28, -124.84] | - | - | 7 |
| no_live | 1410 | 2203 | -58.535 | -2.66 | [-73.60, -42.52] | +113.988 [+65.549, +157.658] | BETTER | 2 |
| active_only | 9844 | 31072 | +83.625 | +0.27 | [-16.34, +205.50] | +256.148 [+147.024, +377.529] | BETTER | 6 |
| no_live_active | 1153 | 1867 | -12.768 | -0.68 | [-41.87, +18.82] | +159.756 [+101.413, +214.012] | BETTER | 2 |

units (run x market with activity) = 1126. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
