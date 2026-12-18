# Paper lab report

runs=19  total_minutes=6040 (~100.7 h)  trades_seen=229684  price-convention in/inverted=227637/56

stops: {'time': 19} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3581 | 7166 | -110.534 | -1.54 | [-141.98, -76.13] | - | - | 5 |
| no_live | 1175 | 1735 | -47.160 | -2.72 | [-62.59, -31.50] | +63.375 [+29.079, +93.485] | BETTER | 2 |
| active_only | 7126 | 22074 | +40.687 | +0.18 | [-50.78, +142.12] | +151.221 [+66.777, +249.166] | BETTER | 5 |
| no_live_active | 978 | 1541 | -19.739 | -1.28 | [-47.82, +7.78] | +90.795 [+48.082, +132.298] | BETTER | 2 |

units (run x market with activity) = 902. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
