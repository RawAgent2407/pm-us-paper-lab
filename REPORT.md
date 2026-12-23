# Paper lab report

runs=39  total_minutes=12740 (~212.3 h)  trades_seen=786600  price-convention in/inverted=781858/212

stops: {'time': 39} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 6962 | 13984 | -297.100 | -2.12 | [-354.42, -240.70] | - | - | 12 |
| no_live | 2193 | 3646 | -112.199 | -3.08 | [-139.29, -87.88] | +184.901 [+127.091, +240.938] | BETTER | 4 |
| active_only | 12057 | 36950 | -6.170 | -0.02 | [-123.92, +129.88] | +290.930 [+168.831, +429.734] | BETTER | 13 |
| no_live_active | 1718 | 2932 | -24.691 | -0.84 | [-60.44, +12.37] | +272.410 [+205.541, +337.246] | BETTER | 5 |

units (run x market with activity) = 1868. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-cfb-del-miaoh-2026-12-22: -9.789

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
