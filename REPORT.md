# Paper lab report

runs=23  total_minutes=7380 (~123.0 h)  trades_seen=310599  price-convention in/inverted=307752/93

stops: {'time': 23} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 4067 | 8450 | -161.271 | -1.91 | [-204.04, -113.70] | - | - | 6 |
| no_live | 1356 | 2074 | -56.278 | -2.71 | [-71.51, -40.46] | +104.993 [+57.765, +149.040] | BETTER | 2 |
| active_only | 9471 | 29978 | +72.240 | +0.24 | [-27.28, +187.91] | +233.511 [+128.750, +351.898] | BETTER | 5 |
| no_live_active | 1087 | 1769 | -12.202 | -0.69 | [-41.93, +18.64] | +149.069 [+90.912, +202.751] | BETTER | 2 |

units (run x market with activity) = 1061. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
