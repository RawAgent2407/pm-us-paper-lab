# Paper lab report

runs=64  total_minutes=21115 (~351.9 h)  trades_seen=1462121  price-convention in/inverted=1454168/360

stops: {'time': 64} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 11471 | 23662 | -596.905 | -2.52 | [-683.67, -513.55] | - | - | 25 |
| no_live | 3449 | 6010 | -198.660 | -3.31 | [-230.65, -167.54] | +398.246 [+314.079, +482.559] | BETTER | 6 |
| active_only | 20577 | 64400 | +64.725 | +0.10 | [-138.88, +289.28] | +661.630 [+471.018, +882.593] | BETTER | 21 |
| no_live_active | 2534 | 4497 | -60.118 | -1.34 | [-99.81, -17.12] | +536.787 [+444.259, +630.584] | BETTER | 10 |

units (run x market with activity) = 3092. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  aimrc-company1-2026-12-31-google: -15.926
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
