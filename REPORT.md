# Paper lab report

runs=61  total_minutes=20110 (~335.2 h)  trades_seen=1419101  price-convention in/inverted=1411493/346

stops: {'time': 61} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 10963 | 22751 | -564.106 | -2.48 | [-650.86, -478.96] | - | - | 22 |
| no_live | 3275 | 5652 | -189.562 | -3.35 | [-220.55, -159.50] | +374.544 [+291.460, +460.583] | BETTER | 6 |
| active_only | 20202 | 63559 | +61.468 | +0.10 | [-138.32, +288.74] | +625.575 [+438.858, +846.983] | BETTER | 20 |
| no_live_active | 2391 | 4252 | -56.026 | -1.32 | [-97.85, -14.16] | +508.080 [+414.524, +602.038] | BETTER | 9 |

units (run x market with activity) = 2930. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  aimrc-company1-2026-12-31-google: -16.318
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
