# Paper lab report

runs=58  total_minutes=19105 (~318.4 h)  trades_seen=1321021  price-convention in/inverted=1313771/335

stops: {'time': 58} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 10390 | 21563 | -501.902 | -2.33 | [-578.59, -432.09] | - | - | 20 |
| no_live | 3106 | 5314 | -175.027 | -3.29 | [-205.12, -146.26] | +326.875 [+256.380, +401.509] | BETTER | 5 |
| active_only | 19722 | 62279 | +97.344 | +0.16 | [-92.88, +310.38] | +599.246 [+414.022, +816.190] | BETTER | 18 |
| no_live_active | 2305 | 4131 | -46.487 | -1.13 | [-87.03, -5.06] | +455.416 [+373.472, +539.937] | BETTER | 7 |

units (run x market with activity) = 2783. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-cfb-vir-nw-2026-12-26: -14.638
  aec-atp-matalv-juafic-2026-12-20: -13.055

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
