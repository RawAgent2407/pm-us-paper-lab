# Paper lab report

runs=35  total_minutes=11400 (~190.0 h)  trades_seen=755489  price-convention in/inverted=751011/203

stops: {'time': 35} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 6489 | 13128 | -259.760 | -1.98 | [-312.71, -205.58] | - | - | 11 |
| no_live | 2049 | 3331 | -100.225 | -3.01 | [-126.95, -75.42] | +159.535 [+105.083, +211.165] | BETTER | 4 |
| active_only | 11874 | 36590 | +24.342 | +0.07 | [-84.70, +160.51] | +284.103 [+169.268, +417.392] | BETTER | 11 |
| no_live_active | 1630 | 2759 | -22.707 | -0.82 | [-58.75, +14.08] | +237.053 [+171.963, +301.292] | BETTER | 5 |

units (run x market with activity) = 1681. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-atp-leoros-loamas-2026-12-14: -9.614

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
