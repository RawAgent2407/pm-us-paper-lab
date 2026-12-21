# Paper lab report

runs=29  total_minutes=9390 (~156.5 h)  trades_seen=680816  price-convention in/inverted=676966/190

stops: {'time': 29} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 5086 | 10272 | -203.552 | -1.98 | [-250.45, -152.91] | - | - | 10 |
| no_live | 1683 | 2708 | -81.791 | -3.02 | [-107.36, -58.77] | +121.761 [+70.786, +168.114] | BETTER | 4 |
| active_only | 10473 | 32645 | +51.509 | +0.16 | [-56.62, +178.08] | +255.061 [+136.430, +385.132] | BETTER | 9 |
| no_live_active | 1329 | 2183 | -8.317 | -0.38 | [-42.22, +27.21] | +195.235 [+132.617, +252.445] | BETTER | 4 |

units (run x market with activity) = 1382. 

Worst markets for the best-total arm:
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aimrc-company1-2026-12-31-google: -11.094
  aec-atp-leoros-loamas-2026-12-14: -9.614
  asc-nfl-den-lv-2026-12-20-neg-6pt5: -6.567

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
