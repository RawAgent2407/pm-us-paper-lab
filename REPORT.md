# Paper lab report

runs=59  total_minutes=19440 (~324.0 h)  trades_seen=1407179  price-convention in/inverted=1399762/345

stops: {'time': 59} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 10582 | 21844 | -530.359 | -2.43 | [-611.38, -453.49] | - | - | 21 |
| no_live | 3160 | 5419 | -185.514 | -3.42 | [-216.30, -155.61] | +344.846 [+270.727, +424.367] | BETTER | 6 |
| active_only | 19847 | 62490 | +78.565 | +0.13 | [-117.74, +297.83] | +608.924 [+422.443, +832.879] | BETTER | 19 |
| no_live_active | 2326 | 4159 | -51.934 | -1.25 | [-93.53, -11.36] | +478.425 [+393.197, +566.959] | BETTER | 8 |

units (run x market with activity) = 2841. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-cfb-vir-nw-2026-12-26: -14.638
  aec-atp-matalv-juafic-2026-12-20: -13.055

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
