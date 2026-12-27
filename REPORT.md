# Paper lab report

runs=54  total_minutes=17765 (~296.1 h)  trades_seen=1205110  price-convention in/inverted=1198877/284

stops: {'time': 54} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 9636 | 20114 | -468.599 | -2.33 | [-543.89, -398.56] | - | - | 18 |
| no_live | 2884 | 4953 | -158.868 | -3.21 | [-188.67, -129.65] | +309.732 [+239.976, +383.512] | BETTER | 5 |
| active_only | 18876 | 60149 | +119.900 | +0.20 | [-76.36, +332.08] | +588.500 [+407.019, +804.497] | BETTER | 17 |
| no_live_active | 2150 | 3908 | -37.013 | -0.95 | [-74.71, +2.74] | +431.586 [+353.902, +515.195] | BETTER | 7 |

units (run x market with activity) = 2570. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-cfb-vir-nw-2026-12-26: -14.638
  aec-atp-matalv-juafic-2026-12-20: -13.055

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
