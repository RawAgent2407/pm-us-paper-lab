# Paper lab report

runs=17  total_minutes=5370 (~89.5 h)  trades_seen=217393  price-convention in/inverted=215448/39

stops: {'time': 17} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3379 | 6791 | -86.803 | -1.28 | [-116.67, -52.31] | - | - | 3 |
| no_live | 1087 | 1585 | -36.919 | -2.33 | [-51.11, -22.20] | +49.883 [+15.396, +80.126] | BETTER | 2 |
| active_only | 6909 | 21526 | +45.827 | +0.21 | [-42.95, +149.78] | +132.629 [+50.522, +230.923] | BETTER | 5 |
| no_live_active | 919 | 1437 | -13.835 | -0.96 | [-40.28, +12.53] | +72.968 [+30.043, +113.648] | BETTER | 2 |

units (run x market with activity) = 813. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -9.618
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
