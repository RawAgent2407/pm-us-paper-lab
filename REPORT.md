# Paper lab report

runs=50  total_minutes=16425 (~273.8 h)  trades_seen=1067780  price-convention in/inverted=1062092/244

stops: {'time': 50} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 8442 | 17036 | -402.943 | -2.37 | [-466.08, -341.21] | - | - | 15 |
| no_live | 2712 | 4614 | -150.125 | -3.25 | [-178.89, -122.82] | +252.818 [+191.865, +317.440] | BETTER | 5 |
| active_only | 17609 | 56545 | +144.729 | +0.26 | [-41.92, +355.05] | +547.672 [+361.042, +754.941] | BETTER | 15 |
| no_live_active | 2033 | 3711 | -29.177 | -0.79 | [-65.89, +9.69] | +373.767 [+304.461, +449.070] | BETTER | 6 |

units (run x market with activity) = 2391. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -16.318
  aec-nba-gs-lac-2026-12-23: -14.895
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
