# Paper lab report

runs=75  total_minutes=24800 (~413.3 h)  trades_seen=1678155  price-convention in/inverted=1668929/426

stops: {'time': 75} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 13522 | 28093 | -620.879 | -2.21 | [-732.62, -500.63] | - | - | 26 |
| no_live | 4134 | 7339 | -215.254 | -2.93 | [-248.43, -183.35] | +405.625 [+287.534, +515.895] | BETTER | 6 |
| active_only | 23291 | 71836 | +88.987 | +0.12 | [-159.35, +353.80] | +709.866 [+504.917, +938.120] | BETTER | 27 |
| no_live_active | 3183 | 5833 | -50.563 | -0.87 | [-100.55, +1.00] | +570.315 [+439.038, +690.207] | BETTER | 12 |

units (run x market with activity) = 3602. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
