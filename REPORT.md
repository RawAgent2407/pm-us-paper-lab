# Paper lab report

runs=53  total_minutes=17430 (~290.5 h)  trades_seen=1153738  price-convention in/inverted=1147681/271

stops: {'time': 53} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 9063 | 18618 | -437.239 | -2.35 | [-504.79, -371.07] | - | - | 17 |
| no_live | 2839 | 4856 | -156.960 | -3.23 | [-186.89, -128.00] | +280.278 [+216.282, +349.192] | BETTER | 5 |
| active_only | 18409 | 58868 | +136.119 | +0.23 | [-50.74, +344.86] | +573.358 [+389.414, +777.290] | BETTER | 16 |
| no_live_active | 2117 | 3863 | -36.106 | -0.93 | [-73.36, +4.42] | +401.133 [+326.998, +479.942] | BETTER | 7 |

units (run x market with activity) = 2515. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
