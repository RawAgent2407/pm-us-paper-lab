# Paper lab report

runs=60  total_minutes=19775 (~329.6 h)  trades_seen=1418098  price-convention in/inverted=1410549/346

stops: {'time': 60} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 10877 | 22600 | -560.024 | -2.48 | [-649.12, -476.65] | - | - | 22 |
| no_live | 3211 | 5524 | -187.713 | -3.40 | [-218.75, -156.78] | +372.310 [+287.950, +459.191] | BETTER | 6 |
| active_only | 20171 | 63508 | +62.960 | +0.10 | [-132.06, +277.88] | +622.984 [+439.743, +838.692] | BETTER | 20 |
| no_live_active | 2362 | 4201 | -54.535 | -1.30 | [-95.95, -13.87] | +505.488 [+411.935, +599.276] | BETTER | 9 |

units (run x market with activity) = 2892. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  aimrc-company1-2026-12-31-google: -16.318
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
