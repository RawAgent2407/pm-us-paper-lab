# Paper lab report

runs=37  total_minutes=12070 (~201.2 h)  trades_seen=767902  price-convention in/inverted=763270/204

stops: {'time': 37} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 6741 | 13565 | -276.420 | -2.04 | [-331.00, -221.63] | - | - | 11 |
| no_live | 2118 | 3501 | -106.334 | -3.04 | [-132.88, -82.48] | +170.086 [+115.462, +223.412] | BETTER | 4 |
| active_only | 12003 | 36888 | +2.607 | +0.01 | [-113.84, +134.04] | +279.027 [+160.456, +417.067] | BETTER | 12 |
| no_live_active | 1687 | 2891 | -24.721 | -0.86 | [-60.37, +13.86] | +251.699 [+189.114, +316.517] | BETTER | 5 |

units (run x market with activity) = 1791. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-cfb-del-miaoh-2026-12-22: -9.789

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
