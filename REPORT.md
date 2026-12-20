# Paper lab report

runs=25  total_minutes=8050 (~134.2 h)  trades_seen=522642  price-convention in/inverted=519413/146

stops: {'time': 25} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 4560 | 9391 | -176.523 | -1.88 | [-220.50, -130.95] | - | - | 7 |
| no_live | 1500 | 2376 | -55.981 | -2.36 | [-72.75, -38.86] | +120.541 [+74.975, +163.757] | BETTER | 2 |
| active_only | 10090 | 31716 | +86.382 | +0.27 | [-15.90, +206.34] | +262.904 [+153.703, +389.330] | BETTER | 7 |
| no_live_active | 1199 | 1939 | -9.938 | -0.51 | [-38.74, +21.46] | +166.584 [+112.822, +222.393] | BETTER | 2 |

units (run x market with activity) = 1192. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
