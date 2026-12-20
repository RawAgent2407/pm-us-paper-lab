# Paper lab report

runs=26  total_minutes=8385 (~139.8 h)  trades_seen=524034  price-convention in/inverted=520788/146

stops: {'time': 26} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 4631 | 9509 | -180.486 | -1.90 | [-224.08, -135.25] | - | - | 7 |
| no_live | 1529 | 2434 | -56.272 | -2.31 | [-73.53, -39.29] | +124.214 [+78.505, +166.929] | BETTER | 2 |
| active_only | 10124 | 31748 | +86.188 | +0.27 | [-17.52, +201.46] | +266.673 [+155.061, +385.560] | BETTER | 7 |
| no_live_active | 1202 | 1944 | -9.854 | -0.51 | [-38.85, +22.34] | +170.631 [+113.579, +227.027] | BETTER | 2 |

units (run x market with activity) = 1222. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
