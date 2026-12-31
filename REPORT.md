# Paper lab report

runs=73  total_minutes=24130 (~402.2 h)  trades_seen=1652127  price-convention in/inverted=1643285/370

stops: {'time': 73} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 13261 | 27660 | -608.361 | -2.20 | [-719.46, -486.15] | - | - | 26 |
| no_live | 4027 | 7153 | -212.665 | -2.97 | [-245.45, -180.92] | +395.696 [+274.025, +506.715] | BETTER | 6 |
| active_only | 23030 | 71293 | +103.218 | +0.14 | [-133.13, +366.31] | +711.579 [+510.462, +934.779] | BETTER | 25 |
| no_live_active | 3031 | 5544 | -65.822 | -1.19 | [-109.99, -20.21] | +542.539 [+413.592, +663.116] | BETTER | 12 |

units (run x market with activity) = 3510. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
