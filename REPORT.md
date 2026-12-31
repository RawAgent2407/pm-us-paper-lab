# Paper lab report

runs=74  total_minutes=24465 (~407.8 h)  trades_seen=1653529  price-convention in/inverted=1644615/370

stops: {'time': 74} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 13369 | 27812 | -614.386 | -2.21 | [-724.35, -495.25] | - | - | 26 |
| no_live | 4078 | 7233 | -214.571 | -2.97 | [-247.25, -182.83] | +399.815 [+280.524, +509.830] | BETTER | 6 |
| active_only | 23140 | 71490 | +94.461 | +0.13 | [-145.91, +357.90] | +708.848 [+504.105, +936.342] | BETTER | 26 |
| no_live_active | 3110 | 5665 | -65.634 | -1.16 | [-110.37, -20.22] | +548.752 [+419.592, +665.556] | BETTER | 12 |

units (run x market with activity) = 3551. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
