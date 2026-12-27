# Paper lab report

runs=56  total_minutes=18435 (~307.2 h)  trades_seen=1224179  price-convention in/inverted=1217469/286

stops: {'time': 56} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 10046 | 21071 | -477.238 | -2.26 | [-554.17, -407.81] | - | - | 18 |
| no_live | 2979 | 5104 | -164.829 | -3.23 | [-194.43, -135.92] | +312.410 [+243.338, +386.950] | BETTER | 5 |
| active_only | 19496 | 61897 | +103.237 | +0.17 | [-92.25, +322.93] | +580.475 [+392.709, +797.618] | BETTER | 18 |
| no_live_active | 2211 | 4002 | -39.993 | -1.00 | [-79.03, -0.58] | +437.245 [+357.718, +518.864] | BETTER | 7 |

units (run x market with activity) = 2668. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-cfb-vir-nw-2026-12-26: -14.638
  aec-atp-matalv-juafic-2026-12-20: -13.055

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
