# Paper lab report

runs=20  total_minutes=6375 (~106.2 h)  trades_seen=252779  price-convention in/inverted=250660/66

stops: {'time': 20} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3719 | 7510 | -115.965 | -1.54 | [-147.28, -80.42] | - | - | 5 |
| no_live | 1213 | 1827 | -47.755 | -2.61 | [-63.37, -32.05] | +68.210 [+32.909, +98.548] | BETTER | 2 |
| active_only | 7312 | 22581 | +40.164 | +0.18 | [-51.22, +143.37] | +156.129 [+67.305, +257.379] | BETTER | 5 |
| no_live_active | 1009 | 1630 | -17.463 | -1.07 | [-44.39, +9.57] | +98.502 [+53.761, +141.023] | BETTER | 2 |

units (run x market with activity) = 939. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
