# Paper lab report

runs=18  total_minutes=5705 (~95.1 h)  trades_seen=219056  price-convention in/inverted=217092/39

stops: {'time': 18} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3487 | 6976 | -100.331 | -1.44 | [-130.99, -64.53] | - | - | 4 |
| no_live | 1114 | 1645 | -41.984 | -2.55 | [-57.10, -27.03] | +58.347 [+24.273, +88.308] | BETTER | 2 |
| active_only | 6973 | 21616 | +40.798 | +0.19 | [-49.73, +146.76] | +141.130 [+55.321, +244.499] | BETTER | 5 |
| no_live_active | 947 | 1473 | -15.391 | -1.05 | [-43.46, +11.02] | +84.941 [+40.623, +126.196] | BETTER | 2 |

units (run x market with activity) = 858. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -9.618
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
