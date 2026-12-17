# Paper lab report

runs=15  total_minutes=4700 (~78.3 h)  trades_seen=160902  price-convention in/inverted=159600/36

stops: {'time': 15} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3004 | 6049 | -66.447 | -1.10 | [-94.79, -32.15] | - | - | 2 |
| no_live | 918 | 1319 | -31.171 | -2.36 | [-44.64, -17.23] | +35.276 [+0.763, +63.771] | BETTER | 1 |
| active_only | 5551 | 16925 | -13.282 | -0.08 | [-76.70, +70.00] | +53.165 [-9.861, +130.211] | INCONCLUSIVE | 5 |
| no_live_active | 754 | 1181 | -15.630 | -1.32 | [-42.85, +10.29] | +50.817 [+5.997, +90.736] | BETTER | 2 |

units (run x market with activity) = 668. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -9.618
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
