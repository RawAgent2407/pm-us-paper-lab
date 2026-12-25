# Paper lab report

runs=48  total_minutes=15755 (~262.6 h)  trades_seen=934264  price-convention in/inverted=928788/228

stops: {'time': 48} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 8098 | 16421 | -392.304 | -2.39 | [-459.25, -329.91] | - | - | 15 |
| no_live | 2577 | 4368 | -142.627 | -3.27 | [-171.11, -114.99] | +249.676 [+188.598, +318.100] | BETTER | 4 |
| active_only | 15778 | 50535 | +59.243 | +0.12 | [-109.18, +245.89] | +451.547 [+286.919, +644.818] | BETTER | 15 |
| no_live_active | 1951 | 3533 | -31.537 | -0.89 | [-68.28, +6.02] | +360.766 [+291.297, +435.041] | BETTER | 5 |

units (run x market with activity) = 2271. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
