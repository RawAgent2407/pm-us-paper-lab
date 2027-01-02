# Paper lab report

runs=81  total_minutes=26810 (~446.8 h)  trades_seen=1903195  price-convention in/inverted=1893007/488

stops: {'time': 81} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 14922 | 31364 | -635.443 | -2.03 | [-754.86, -508.92] | - | - | 28 |
| no_live | 4458 | 8034 | -231.529 | -2.88 | [-265.06, -200.22] | +403.914 [+278.022, +525.631] | BETTER | 7 |
| active_only | 28175 | 88530 | +724.605 | +0.82 | [-95.35, +1911.72] | +1360.048 [+587.099, +2545.271] | BETTER | 30 |
| no_live_active | 3647 | 6803 | -51.324 | -0.75 | [-101.20, +1.63] | +584.120 [+445.076, +712.773] | BETTER | 12 |

units (run x market with activity) = 3883. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
