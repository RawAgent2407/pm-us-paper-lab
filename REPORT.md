# Paper lab report

runs=30  total_minutes=9725 (~162.1 h)  trades_seen=688343  price-convention in/inverted=684448/190

stops: {'time': 30} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 5486 | 11394 | -212.450 | -1.86 | [-259.03, -160.26] | - | - | 10 |
| no_live | 1725 | 2755 | -85.760 | -3.11 | [-112.57, -62.22] | +126.690 [+74.651, +173.556] | BETTER | 4 |
| active_only | 11164 | 35167 | +52.136 | +0.15 | [-55.01, +180.32] | +264.586 [+148.941, +395.278] | BETTER | 9 |
| no_live_active | 1364 | 2221 | -11.343 | -0.51 | [-45.41, +24.43] | +201.107 [+140.821, +258.621] | BETTER | 4 |

units (run x market with activity) = 1442. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-atp-leoros-loamas-2026-12-14: -9.614
  asc-nfl-den-lv-2026-12-20-neg-6pt5: -6.567

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
