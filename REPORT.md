# Paper lab report

runs=80  total_minutes=26475 (~441.2 h)  trades_seen=1877091  price-convention in/inverted=1867020/477

stops: {'time': 80} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 14695 | 30846 | -612.283 | -1.98 | [-733.90, -488.39] | - | - | 27 |
| no_live | 4409 | 7944 | -229.416 | -2.89 | [-263.90, -197.48] | +382.867 [+261.879, +502.072] | BETTER | 7 |
| active_only | 28083 | 88160 | +744.513 | +0.84 | [-79.88, +1910.75] | +1356.796 [+576.492, +2528.093] | BETTER | 29 |
| no_live_active | 3599 | 6702 | -52.278 | -0.78 | [-102.51, +0.11] | +560.005 [+421.240, +689.125] | BETTER | 12 |

units (run x market with activity) = 3832. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
