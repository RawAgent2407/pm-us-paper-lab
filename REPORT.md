# Paper lab report

runs=63  total_minutes=20780 (~346.3 h)  trades_seen=1424295  price-convention in/inverted=1416558/346

stops: {'time': 63} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 11305 | 23286 | -585.277 | -2.51 | [-674.06, -500.24] | - | - | 24 |
| no_live | 3397 | 5905 | -196.701 | -3.33 | [-228.32, -165.41] | +388.576 [+303.430, +473.814] | BETTER | 6 |
| active_only | 20322 | 63714 | +61.076 | +0.10 | [-138.81, +277.48] | +646.353 [+462.876, +864.440] | BETTER | 20 |
| no_live_active | 2468 | 4382 | -56.779 | -1.30 | [-95.86, -15.55] | +528.498 [+435.165, +622.517] | BETTER | 9 |

units (run x market with activity) = 3034. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  aimrc-company1-2026-12-31-google: -15.926
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
