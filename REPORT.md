# Paper lab report

runs=27  total_minutes=8720 (~145.3 h)  trades_seen=529231  price-convention in/inverted=525943/146

stops: {'time': 27} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 4752 | 9681 | -189.161 | -1.95 | [-233.23, -143.00] | - | - | 8 |
| no_live | 1586 | 2534 | -58.264 | -2.30 | [-75.66, -41.18] | +130.896 [+85.148, +174.192] | BETTER | 2 |
| active_only | 10169 | 31824 | +84.079 | +0.26 | [-17.46, +205.61] | +273.239 [+162.471, +397.976] | BETTER | 7 |
| no_live_active | 1227 | 1977 | -10.549 | -0.53 | [-40.42, +21.00] | +178.612 [+122.745, +232.865] | BETTER | 2 |

units (run x market with activity) = 1265. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
