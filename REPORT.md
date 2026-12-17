# Paper lab report

runs=13  total_minutes=4030 (~67.2 h)  trades_seen=151942  price-convention in/inverted=150863/30

stops: {'time': 13} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 2536 | 4959 | -71.211 | -1.44 | [-87.35, -55.80] | - | - | 1 |
| no_live | 785 | 1171 | -24.239 | -2.07 | [-34.95, -14.30] | +46.972 [+32.241, +61.589] | BETTER | 0 |
| active_only | 5186 | 15931 | -15.734 | -0.10 | [-76.85, +64.80] | +55.477 [-5.376, +133.150] | INCONCLUSIVE | 4 |
| no_live_active | 627 | 1072 | -10.303 | -0.96 | [-36.54, +16.29] | +60.908 [+30.145, +91.385] | BETTER | 1 |

units (run x market with activity) = 593. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -14.271
  aimrc-company1-2026-12-31-anthro: -4.652
  tec-nfl-dpoy-2027-02-11-w-wiland: -1.764
  opdc-trump-resig-2027-12-31: -1.739
  aimrc-company1-2026-12-31-openai: -1.166

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
