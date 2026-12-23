# Paper lab report

runs=38  total_minutes=12405 (~206.8 h)  trades_seen=786002  price-convention in/inverted=781294/212

stops: {'time': 38} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 6901 | 13899 | -293.669 | -2.11 | [-350.30, -237.78] | - | - | 12 |
| no_live | 2163 | 3602 | -111.262 | -3.09 | [-138.24, -86.67] | +182.407 [+125.253, +238.818] | BETTER | 4 |
| active_only | 12039 | 36922 | -5.505 | -0.01 | [-123.83, +132.55] | +288.164 [+167.018, +425.925] | BETTER | 13 |
| no_live_active | 1708 | 2913 | -24.316 | -0.83 | [-60.39, +13.15] | +269.353 [+204.368, +334.369] | BETTER | 5 |

units (run x market with activity) = 1845. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-cfb-del-miaoh-2026-12-22: -9.789

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
