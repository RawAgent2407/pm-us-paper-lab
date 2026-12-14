# Paper lab report

runs=2  total_minutes=345 (~5.8 h)  trades_seen=3853  price-convention in/inverted=3750/2

stops: {'time': 2} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 166 | 426 | -4.435 | -1.04 | [-8.35, +0.34] | - | - | 0 |
| no_live | 48 | 132 | -0.852 | -0.65 | [-5.20, +3.64] | +3.583 [-1.481, +8.491] | INCONCLUSIVE | 0 |
| active_only | 304 | 878 | -9.707 | -1.11 | [-28.93, -0.00] | -5.272 [-29.173, +8.184] | INCONCLUSIVE | 1 |
| no_live_active | 43 | 147 | -0.822 | -0.56 | [-3.12, +1.17] | +3.614 [-0.945, +7.200] | INCONCLUSIVE | 0 |

units (run x market with activity) = 43. **Too few units (<100) to trust any verdict.**

Worst markets for the best-total arm:
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  tec-nfl-mvp-2027-02-11-w-bropur: -0.233
  tec-nfl-dpoy-2027-02-11-w-frewar: -0.156
  asc-nfl-pit-jax-2026-12-14-pos-6pt5: +0.699

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
