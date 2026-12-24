# Paper lab report

runs=42  total_minutes=13745 (~229.1 h)  trades_seen=836467  price-convention in/inverted=831536/212

stops: {'time': 42} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 7328 | 14696 | -324.101 | -2.21 | [-380.28, -266.77] | - | - | 12 |
| no_live | 2339 | 3935 | -123.090 | -3.13 | [-151.52, -97.66] | +201.011 [+143.802, +258.382] | BETTER | 4 |
| active_only | 13494 | 42152 | -24.501 | -0.06 | [-144.59, +99.54] | +299.599 [+172.470, +431.418] | BETTER | 14 |
| no_live_active | 1802 | 3131 | -31.647 | -1.01 | [-68.49, +6.19] | +292.454 [+225.280, +359.500] | BETTER | 5 |

units (run x market with activity) = 2024. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-cfb-del-miaoh-2026-12-22: -9.789

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
