# Paper lab report

runs=16  total_minutes=5035 (~83.9 h)  trades_seen=201014  price-convention in/inverted=199600/37

stops: {'time': 16} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3218 | 6434 | -81.420 | -1.27 | [-111.17, -46.95] | - | - | 3 |
| no_live | 1015 | 1470 | -34.352 | -2.34 | [-48.23, -19.98] | +47.068 [+11.844, +77.463] | BETTER | 2 |
| active_only | 5956 | 17860 | -6.612 | -0.04 | [-71.54, +78.72] | +74.808 [+10.966, +152.225] | BETTER | 5 |
| no_live_active | 863 | 1386 | -12.878 | -0.93 | [-38.67, +13.32] | +68.542 [+25.464, +109.110] | BETTER | 2 |

units (run x market with activity) = 750. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -9.618
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
