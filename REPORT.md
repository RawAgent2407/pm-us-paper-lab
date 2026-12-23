# Paper lab report

runs=41  total_minutes=13410 (~223.5 h)  trades_seen=798610  price-convention in/inverted=793788/212

stops: {'time': 41} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 7172 | 14389 | -314.160 | -2.18 | [-369.72, -255.69] | - | - | 12 |
| no_live | 2293 | 3826 | -121.882 | -3.19 | [-150.56, -96.27] | +192.277 [+133.998, +250.877] | BETTER | 4 |
| active_only | 12322 | 37756 | -11.894 | -0.03 | [-132.10, +112.98] | +302.266 [+180.942, +433.135] | BETTER | 13 |
| no_live_active | 1786 | 3080 | -31.248 | -1.01 | [-68.16, +6.81] | +282.911 [+216.161, +349.371] | BETTER | 5 |

units (run x market with activity) = 1961. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-cfb-del-miaoh-2026-12-22: -9.789

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
