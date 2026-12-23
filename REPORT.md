# Paper lab report

runs=40  total_minutes=13075 (~217.9 h)  trades_seen=787882  price-convention in/inverted=783099/212

stops: {'time': 40} 

| arm | fills | volume $ | P&L $ | P&L per $100 vol | 90% CI of P&L | vs base (paired) | verdict | halted runs |
|---|---|---|---|---|---|---|---|---|
| base | 7076 | 14180 | -307.431 | -2.17 | [-363.40, -251.10] | - | - | 12 |
| no_live | 2246 | 3727 | -117.683 | -3.16 | [-145.58, -92.66] | +189.748 [+132.286, +244.758] | BETTER | 4 |
| active_only | 12095 | 37018 | -12.023 | -0.03 | [-131.42, +122.54] | +295.408 [+171.275, +429.313] | BETTER | 13 |
| no_live_active | 1746 | 2986 | -29.271 | -0.98 | [-64.87, +7.36] | +278.160 [+210.229, +343.156] | BETTER | 5 |

units (run x market with activity) = 1913. 

Worst markets for the best-total arm:
  aec-nba-chi-mia-2026-12-21: -18.226
  aimrc-company1-2026-12-31-google: -13.742
  aec-atp-matalv-juafic-2026-12-20: -13.055
  asc-cfb-kenest-tulsa-2026-12-15-pos-4pt5: -11.557
  aec-cfb-del-miaoh-2026-12-22: -9.789

Notes: P&L = cash flow + open inventory at last bid - full taker fee on flatten. Fills use real trade prints (conservative, no queue credit, no rebates).
