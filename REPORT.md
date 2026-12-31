# Paper lab report

runs=72  total_minutes=23795 (~396.6 h)  trades_seen=1639367  price-convention in/inverted=1630672/367

stops: {'time': 72} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 12440 | 25599 | -647.531 | -2.53 | [-737.41, -563.95] | - | - | 26 |
| no_live | 3936 | 6938 | -214.805 | -3.10 | [-247.73, -183.39] | +432.726 [+351.794, +519.825] | BETTER | 6 |
| active_only | 21909 | 68198 | +29.215 | +0.04 | [-170.93, +257.04] | +676.746 [+487.861, +896.644] | BETTER | 25 |
| no_live_active | 2953 | 5382 | -69.377 | -1.29 | [-112.71, -26.25] | +578.153 [+483.878, +671.803] | BETTER | 12 |

units (run x market with activity) = 3470. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
