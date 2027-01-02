# Paper lab report

runs=83  total_minutes=27480 (~458.0 h)  trades_seen=1910691  price-convention in/inverted=1900437/488

stops: {'time': 83} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 15247 | 32031 | -659.344 | -2.06 | [-782.18, -536.95] | - | - | 29 |
| no_live | 4559 | 8275 | -236.236 | -2.85 | [-269.69, -204.61] | +423.108 [+296.180, +544.440] | BETTER | 7 |
| active_only | 28353 | 89077 | +717.609 | +0.81 | [-95.63, +1912.38] | +1376.953 [+599.211, +2570.513] | BETTER | 31 |
| no_live_active | 3714 | 6973 | -50.267 | -0.72 | [-101.31, +3.44] | +609.076 [+471.841, +738.609] | BETTER | 12 |

units (run x market with activity) = 3964. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
