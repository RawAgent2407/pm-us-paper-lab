# Paper lab report

runs=79  total_minutes=26140 (~435.7 h)  trades_seen=1832680  price-convention in/inverted=1822705/457

stops: {'time': 79} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 14273 | 29912 | -640.848 | -2.14 | [-753.74, -520.04] | - | - | 27 |
| no_live | 4345 | 7797 | -226.994 | -2.91 | [-260.10, -194.42] | +413.855 [+296.475, +525.294] | BETTER | 7 |
| active_only | 27337 | 86427 | +699.036 | +0.81 | [-105.81, +1874.77] | +1339.884 [+568.495, +2526.519] | BETTER | 29 |
| no_live_active | 3483 | 6503 | -51.687 | -0.79 | [-102.70, -0.14] | +589.161 [+459.152, +711.716] | BETTER | 12 |

units (run x market with activity) = 3767. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
