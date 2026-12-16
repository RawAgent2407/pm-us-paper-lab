# Paper lab report

runs=10  total_minutes=3025 (~50.4 h)  trades_seen=115757  price-convention in/inverted=114907/24

stops: {'time': 10} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 1846 | 3463 | -64.953 | -1.88 | [-77.02, -53.09] | - | - | 1 |
| no_live | 531 | 746 | -23.044 | -3.09 | [-31.15, -15.49] | +41.909 [+30.476, +53.401] | BETTER | 0 |
| active_only | 2237 | 6192 | -50.815 | -0.82 | [-89.92, -17.91] | +14.138 [-27.688, +50.288] | INCONCLUSIVE | 4 |
| no_live_active | 415 | 723 | -14.831 | -2.05 | [-37.74, +2.72] | +50.122 [+25.972, +71.185] | BETTER | 1 |

units (run x market with activity) = 448. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -10.705
  aimrc-company1-2026-12-31-anthro: -4.641
  opdc-trump-resig-2027-12-31: -1.739
  aimrc-company1-2026-12-31-openai: -1.535
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
