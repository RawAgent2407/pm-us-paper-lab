# Paper lab report

runs=76  total_minutes=25135 (~418.9 h)  trades_seen=1719755  price-convention in/inverted=1710366/426

stops: {'time': 76} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 13697 | 28569 | -631.476 | -2.21 | [-743.16, -514.55] | - | - | 27 |
| no_live | 4217 | 7551 | -221.044 | -2.93 | [-253.79, -189.49] | +410.432 [+291.438, +523.029] | BETTER | 7 |
| active_only | 23699 | 73224 | +81.710 | +0.11 | [-161.85, +338.67] | +713.186 [+509.341, +939.624] | BETTER | 28 |
| no_live_active | 3318 | 6216 | -48.846 | -0.79 | [-99.04, +2.25] | +582.630 [+453.605, +702.274] | BETTER | 12 |

units (run x market with activity) = 3652. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -17.162
  aec-nba-orl-cha-2026-12-29-v2: -17.101
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
