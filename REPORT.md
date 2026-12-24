# Paper lab report

runs=44  total_minutes=14415 (~240.2 h)  trades_seen=852956  price-convention in/inverted=847756/214

stops: {'time': 44} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 7628 | 15535 | -354.981 | -2.28 | [-419.02, -293.95] | - | - | 13 |
| no_live | 2400 | 4042 | -127.375 | -3.15 | [-154.72, -100.79] | +227.606 [+167.164, +295.695] | BETTER | 4 |
| active_only | 13672 | 42755 | -36.453 | -0.09 | [-157.42, +93.52] | +318.527 [+199.512, +448.117] | BETTER | 15 |
| no_live_active | 1824 | 3176 | -32.382 | -1.02 | [-68.21, +4.15] | +322.599 [+251.977, +395.356] | BETTER | 5 |

units (run x market with activity) = 2096. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -21.424
  aimrc-company1-2026-12-31-anthro: -9.470
  tec-nfl-oroy-2027-02-11-w-joncol: -5.652
  tec-nfl-dpoy-2027-02-11-w-frewar: -4.197
  tec-nfl-dpoy-2027-02-11-w-wiland: -3.896

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
