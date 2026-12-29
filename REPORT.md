# Paper lab report

runs=65  total_minutes=21450 (~357.5 h)  trades_seen=1463012  price-convention in/inverted=1455027/360

stops: {'time': 65} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 11550 | 23791 | -601.158 | -2.53 | [-690.56, -516.46] | - | - | 25 |
| no_live | 3504 | 6101 | -199.460 | -3.27 | [-231.18, -168.90] | +401.699 [+316.975, +487.734] | BETTER | 6 |
| active_only | 20607 | 64440 | +64.197 | +0.10 | [-138.28, +289.97] | +665.355 [+478.502, +886.422] | BETTER | 21 |
| no_live_active | 2553 | 4531 | -60.547 | -1.34 | [-101.22, -18.43] | +540.611 [+445.877, +637.210] | BETTER | 10 |

units (run x market with activity) = 3125. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  tsc-nfl-jax-dal-2026-12-27-total-56pt5: -16.948
  aimrc-company1-2026-12-31-google: -15.926
  tsc-nfl-jax-dal-2026-12-27-total-55pt5: -15.734
  aec-nba-gs-lac-2026-12-23: -14.895

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
