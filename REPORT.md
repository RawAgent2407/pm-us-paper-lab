# Paper lab report

runs=77  total_minutes=25470 (~424.5 h)  trades_seen=1771399  price-convention in/inverted=1761513/453

stops: {'time': 77} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 14083 | 29553 | -627.374 | -2.12 | [-738.25, -507.73] | - | - | 27 |
| no_live | 4266 | 7624 | -221.871 | -2.91 | [-254.53, -189.71] | +405.503 [+287.679, +518.388] | BETTER | 7 |
| active_only | 27195 | 86252 | +712.028 | +0.83 | [-96.96, +1884.73] | +1339.401 [+570.392, +2522.838] | BETTER | 28 |
| no_live_active | 3381 | 6313 | -48.204 | -0.76 | [-98.77, +2.32] | +579.169 [+446.680, +700.211] | BETTER | 12 |

units (run x market with activity) = 3690. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
