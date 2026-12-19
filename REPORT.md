# Paper lab report

runs=21  total_minutes=6710 (~111.8 h)  trades_seen=285051  price-convention in/inverted=282266/93

stops: {'time': 21} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3908 | 8138 | -151.065 | -1.86 | [-194.11, -107.44] | - | - | 6 |
| no_live | 1267 | 1919 | -51.971 | -2.71 | [-67.67, -36.15] | +99.094 [+55.047, +141.772] | BETTER | 2 |
| active_only | 9421 | 29884 | +76.200 | +0.25 | [-19.13, +187.31] | +227.265 [+129.958, +341.388] | BETTER | 5 |
| no_live_active | 1038 | 1674 | -17.683 | -1.06 | [-44.76, +8.38] | +133.382 [+81.770, +186.367] | BETTER | 2 |

units (run x market with activity) = 990. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
