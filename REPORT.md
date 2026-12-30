# Paper lab report

runs=71  total_minutes=23460 (~391.0 h)  trades_seen=1591179  price-convention in/inverted=1582681/364

stops: {'time': 71} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 12276 | 25310 | -642.343 | -2.54 | [-732.32, -556.98] | - | - | 26 |
| no_live | 3859 | 6791 | -214.113 | -3.15 | [-246.49, -181.67] | +428.231 [+342.017, +515.415] | BETTER | 6 |
| active_only | 21730 | 67613 | +35.263 | +0.05 | [-171.72, +269.27] | +677.606 [+487.046, +906.935] | BETTER | 24 |
| no_live_active | 2912 | 5232 | -59.486 | -1.14 | [-100.42, -17.01] | +582.857 [+489.688, +679.168] | BETTER | 11 |

units (run x market with activity) = 3411. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
