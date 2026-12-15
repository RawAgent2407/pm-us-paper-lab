# Paper lab report

runs=3  total_minutes=680 (~11.3 h)  trades_seen=23355  price-convention in/inverted=23184/2

stops: {'time': 3} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 283 | 661 | -11.875 | -1.80 | [-16.65, -6.82] | - | - | 0 |
| no_live | 93 | 256 | -3.102 | -1.21 | [-7.94, +1.59] | +8.774 [+3.262, +14.382] | BETTER | 0 |
| active_only | 464 | 1173 | -8.056 | -0.69 | [-26.84, +4.52] | +3.820 [-19.224, +18.976] | INCONCLUSIVE | 1 |
| no_live_active | 84 | 233 | +3.777 | +1.62 | [-2.44, +13.20] | +15.653 [+7.839, +25.758] | BETTER | 0 |

units (run x market with activity) = 106. 

Worst markets for the best-total arm:
  tec-nfl-mvp-2027-02-11-w-joebur: -1.132
  tec-nfl-dpoy-2027-02-11-w-frewar: -0.179
  aimrc-code1-2026-12-31-openai: -0.147
  tac-oscars-03-14-2027-bestpic-youcan: -0.105
  aec-cfb-ind-byu-2026-12-18: -0.052

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
