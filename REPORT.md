# Paper lab report

runs=34  total_minutes=11065 (~184.4 h)  trades_seen=754487  price-convention in/inverted=750041/203

stops: {'time': 34} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 6365 | 12994 | -256.065 | -1.97 | [-309.94, -201.12] | - | - | 11 |
| no_live | 2025 | 3264 | -96.124 | -2.94 | [-121.75, -72.18] | +159.941 [+104.498, +214.064] | BETTER | 4 |
| active_only | 11815 | 36540 | +27.537 | +0.08 | [-81.48, +159.72] | +283.602 [+168.368, +414.374] | BETTER | 11 |
| no_live_active | 1618 | 2721 | -18.759 | -0.69 | [-55.86, +18.26] | +237.306 [+175.959, +300.790] | BETTER | 5 |

units (run x market with activity) = 1641. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-atp-leoros-loamas-2026-12-14: -9.614

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
