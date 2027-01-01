# Paper lab report

runs=78  total_minutes=25805 (~430.1 h)  trades_seen=1774036  price-convention in/inverted=1764127/453

stops: {'time': 78} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 14127 | 29657 | -631.737 | -2.13 | [-743.71, -516.30] | - | - | 27 |
| no_live | 4281 | 7667 | -223.228 | -2.91 | [-256.48, -191.25] | +408.509 [+290.289, +521.822] | BETTER | 7 |
| active_only | 27236 | 86293 | +710.732 | +0.82 | [-100.31, +1888.10] | +1342.469 [+576.026, +2540.910] | BETTER | 28 |
| no_live_active | 3387 | 6327 | -48.610 | -0.77 | [-98.78, +1.99] | +583.127 [+451.188, +703.127] | BETTER | 12 |

units (run x market with activity) = 3716. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
