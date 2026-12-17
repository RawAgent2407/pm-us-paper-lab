# Paper lab report

runs=12  total_minutes=3695 (~61.6 h)  trades_seen=133343  price-convention in/inverted=132356/26

stops: {'time': 12} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 2129 | 3940 | -72.313 | -1.84 | [-87.09, -58.28] | - | - | 1 |
| no_live | 710 | 1084 | -23.427 | -2.16 | [-33.52, -14.32] | +48.886 [+36.220, +61.724] | BETTER | 0 |
| active_only | 3068 | 8550 | -54.390 | -0.64 | [-90.60, -21.01] | +17.923 [-22.608, +54.168] | INCONCLUSIVE | 4 |
| no_live_active | 572 | 1010 | -7.418 | -0.73 | [-32.35, +18.49] | +64.895 [+35.765, +93.389] | BETTER | 1 |

units (run x market with activity) = 553. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -10.464
  aimrc-company1-2026-12-31-anthro: -4.706
  tec-nfl-dpoy-2027-02-11-w-wiland: -1.764
  opdc-trump-resig-2027-12-31: -1.739
  aimrc-company1-2026-12-31-openai: -1.166

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
