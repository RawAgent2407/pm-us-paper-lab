# Paper lab report

runs=11  total_minutes=3360 (~56.0 h)  trades_seen=118145  price-convention in/inverted=117223/26

stops: {'time': 11} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 1998 | 3689 | -71.515 | -1.94 | [-84.03, -58.36] | - | - | 1 |
| no_live | 621 | 908 | -24.441 | -2.69 | [-32.86, -16.23] | +47.075 [+34.909, +58.707] | BETTER | 0 |
| active_only | 2334 | 6383 | -52.736 | -0.83 | [-90.56, -19.24] | +18.779 [-22.096, +54.891] | INCONCLUSIVE | 4 |
| no_live_active | 512 | 905 | -5.817 | -0.64 | [-33.02, +18.60] | +65.699 [+35.734, +93.736] | BETTER | 1 |

units (run x market with activity) = 502. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -10.464
  aimrc-company1-2026-12-31-anthro: -4.929
  opdc-trump-resig-2027-12-31: -1.739
  aimrc-company1-2026-12-31-openai: -1.233
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
