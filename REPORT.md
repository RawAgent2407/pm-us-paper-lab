# Paper lab report

runs=55  total_minutes=18100 (~301.7 h)  trades_seen=1222557  price-convention in/inverted=1215873/286

stops: {'time': 55} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 9950 | 20907 | -471.551 | -2.26 | [-548.25, -400.81] | - | - | 18 |
| no_live | 2937 | 5033 | -162.753 | -3.23 | [-192.53, -134.62] | +308.798 [+241.642, +382.593] | BETTER | 5 |
| active_only | 19466 | 61867 | +105.408 | +0.17 | [-85.01, +314.03] | +576.960 [+392.519, +788.306] | BETTER | 18 |
| no_live_active | 2190 | 3974 | -39.406 | -0.99 | [-78.02, -0.25] | +432.145 [+354.796, +512.505] | BETTER | 7 |

units (run x market with activity) = 2629. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-cfb-vir-nw-2026-12-26: -14.638
  aec-atp-matalv-juafic-2026-12-20: -13.055

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
