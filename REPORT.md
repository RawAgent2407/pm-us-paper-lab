# Paper lab report

runs=31  total_minutes=10060 (~167.7 h)  trades_seen=689561  price-convention in/inverted=685632/190

stops: {'time': 31} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 5604 | 11570 | -219.487 | -1.90 | [-266.89, -167.31] | - | - | 10 |
| no_live | 1766 | 2833 | -88.292 | -3.12 | [-114.53, -64.56] | +131.195 [+79.493, +179.052] | BETTER | 4 |
| active_only | 11251 | 35250 | +48.219 | +0.14 | [-57.07, +176.24] | +267.706 [+153.925, +398.459] | BETTER | 9 |
| no_live_active | 1402 | 2266 | -13.121 | -0.58 | [-48.18, +23.91] | +206.366 [+144.160, +264.804] | BETTER | 4 |

units (run x market with activity) = 1488. 

Worst markets for the best-total arm:
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-atp-leoros-loamas-2026-12-14: -9.614
  asc-nfl-den-lv-2026-12-20-neg-6pt5: -6.567

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
