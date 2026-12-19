# Paper lab report

runs=22  total_minutes=7045 (~117.4 h)  trades_seen=286713  price-convention in/inverted=283915/93

stops: {'time': 22} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 3954 | 8217 | -153.550 | -1.87 | [-196.30, -107.80] | - | - | 6 |
| no_live | 1302 | 1961 | -52.588 | -2.68 | [-68.23, -37.03] | +100.961 [+55.876, +144.534] | BETTER | 2 |
| active_only | 9439 | 29904 | +73.949 | +0.25 | [-21.01, +187.10] | +227.498 [+128.544, +344.908] | BETTER | 5 |
| no_live_active | 1056 | 1695 | -19.935 | -1.18 | [-47.16, +6.17] | +133.615 [+79.866, +187.250] | BETTER | 2 |

units (run x market with activity) = 1014. 

Worst markets for the best-total arm:
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  aec-nba-tor-cha-2026-12-14: -5.333
  aec-nfl-pit-jax-2026-12-14: -5.279

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
