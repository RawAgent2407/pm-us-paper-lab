# Paper lab report

runs=49  total_minutes=16090 (~268.2 h)  trades_seen=963549  price-convention in/inverted=958006/228

stops: {'time': 49} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 8245 | 16714 | -397.159 | -2.38 | [-463.12, -334.76] | - | - | 15 |
| no_live | 2620 | 4463 | -147.154 | -3.30 | [-176.59, -118.42] | +250.005 [+186.346, +318.519] | BETTER | 5 |
| active_only | 16670 | 53873 | +68.223 | +0.13 | [-94.42, +253.57] | +465.382 [+297.454, +655.742] | BETTER | 15 |
| no_live_active | 1992 | 3629 | -25.223 | -0.70 | [-64.05, +14.71] | +371.936 [+299.451, +446.652] | BETTER | 5 |

units (run x market with activity) = 2329. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
