# Paper lab report

runs=43  total_minutes=14080 (~234.7 h)  trades_seen=850007  price-convention in/inverted=844858/214

stops: {'time': 43} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 7546 | 15381 | -348.336 | -2.26 | [-414.09, -286.80] | - | - | 13 |
| no_live | 2369 | 3968 | -126.251 | -3.18 | [-154.92, -100.24] | +222.085 [+161.333, +288.265] | BETTER | 4 |
| active_only | 13651 | 42726 | -32.623 | -0.08 | [-151.00, +92.67] | +315.712 [+197.033, +445.349] | BETTER | 15 |
| no_live_active | 1813 | 3149 | -31.683 | -1.01 | [-68.17, +6.00] | +316.653 [+247.194, +388.259] | BETTER | 5 |

units (run x market with activity) = 2056. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -21.424
  aimrc-company1-2026-12-31-anthro: -9.470
  tec-nfl-oroy-2027-02-11-w-joncol: -5.652
  tec-nfl-dpoy-2027-02-11-w-frewar: -4.197
  tec-nfl-dpoy-2027-02-11-w-wiland: -3.896

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
