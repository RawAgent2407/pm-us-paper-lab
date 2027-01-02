# Paper lab report

runs=82  total_minutes=27145 (~452.4 h)  trades_seen=1905265  price-convention in/inverted=1895037/488

stops: {'time': 82} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 15143 | 31780 | -651.311 | -2.05 | [-774.95, -524.30] | - | - | 29 |
| no_live | 4502 | 8113 | -233.053 | -2.87 | [-266.86, -201.52] | +418.258 [+289.616, +539.610] | BETTER | 7 |
| active_only | 28269 | 88845 | +714.933 | +0.80 | [-103.59, +1909.45] | +1366.244 [+591.115, +2567.257] | BETTER | 31 |
| no_live_active | 3663 | 6828 | -52.029 | -0.76 | [-103.22, +1.76] | +599.283 [+457.565, +729.035] | BETTER | 12 |

units (run x market with activity) = 3918. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
