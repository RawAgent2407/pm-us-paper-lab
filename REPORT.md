# Paper lab report

runs=57  total_minutes=18770 (~312.8 h)  trades_seen=1230189  price-convention in/inverted=1223450/287

stops: {'time': 57} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 10177 | 21291 | -487.522 | -2.29 | [-563.65, -416.04] | - | - | 19 |
| no_live | 3031 | 5196 | -168.179 | -3.24 | [-198.67, -139.24] | +319.343 [+248.337, +392.339] | BETTER | 5 |
| active_only | 19520 | 61936 | +101.265 | +0.16 | [-88.72, +311.79] | +588.787 [+400.048, +797.353] | BETTER | 18 |
| no_live_active | 2232 | 4017 | -41.867 | -1.04 | [-80.17, -2.66] | +445.656 [+363.180, +528.978] | BETTER | 7 |

units (run x market with activity) = 2714. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-cfb-vir-nw-2026-12-26: -14.638
  aec-atp-matalv-juafic-2026-12-20: -13.055

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
