# 067 inventory stop-out (inv_stop) on active_only

Status: REJECTED
Author: analyst pass 88   Date: 2026-12-28 UTC   Touches: bot.py prototype only (reverted, NOT on main); no arm   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Run 59: x_ao_newlow300 lost -16.36 on one NFL market (aec-nfl-cle-bal-2026-12-27-v2) holding 40 contracts (NOTES pass 87). active_only worst single file in TEST half is -25.5 (units = rec files, 58 readable of 59; rec/1797504921 truncated, skipped). Loss-cutting for money-maker active_only was the open spec from pass 87. Evidence: 1 market, 1 run (<100 units): weak need.
- Source: own finding / Manager request.

## 2. Change (exactly what) - PROTOTYPE ONLY
- Params inv_stop (default 0 = off) and inv_stop_cd_s=3600: when held avg cost - bid >= inv_stop, taker-sell all at bid - sw_slip(0.005) with fee 0.0695*q*p*(1-p); no BUY in that market for 1h. Avg cost tracked per arm/market.
- Default-off, existing arms unaffected by construction, but NOT shipped so no byte-identical proof needed; bot.py reverted (git checkout), main unchanged.

## 3. Evidence it helps
- Method: each rec file replayed separately (58 units), active_only (min_recent_trades=3) vs same + inv_stop. Split 50/50 by time (29/29); nothing tuned (4 variants fixed a priori: 0.03/0.05/0.08/0.12), so TRAIN is reported only to show sign. Paired diff vs active_only, 90% bootstrap CI over files. Baseline active_only: TRAIN +148.3, TEST +72.5, worst TEST -25.5. Units = $ paper P&L after fees and slippage.

| inv_stop | TRAIN diff | TEST diff | TEST 90% CI | TEST P&L | worst TEST file |
|---|---|---|---|---|---|
| 0.03 | -303.6 | -199.0 | [-413.0,-12.4] | -126.5 | -15.6 |
| 0.05 | -270.5 | -176.4 | [-368.0,-11.0] | -103.9 | -16.2 |
| 0.08 | -231.1 | -156.8 | [-326.6,-15.8] | -84.2 | -19.7 |
| 0.12 | -190.0 | -75.4 | [-172.4,+4.9] | -2.8 | -26.1 |

- 4 variants tried, all negative on both halves; gate (TEST P&L>0 and worst no worse) fails for all. Robustness checks unnecessary (sign is uniformly negative; adverse penalty would only worsen it).
- Interpretation: stopping out pays a taker fee + slippage and sells prices that mean-revert in the maker book; the tail it cuts (-25.5 -> -16) is far smaller than the carry it destroys.

## 4. Alternatives considered
- Do nothing: chosen; active_only +72.5 TEST unaided.
- Cap exposure/inventory (existing max_pos_usd limits are risk limits, not to be changed) - not tested, would not alter the sign of the finding that forced exits cost more than they save.
- Newlow/asklow BUY skips (065 retired, 066 in forward test).

## 5. Risks and rollback
- None: not shipped. Rollback n/a.

## 6. Independent cross-check (SKEPTIC)
- 2026-12-28 Skeptic: NOT re-run (prototype reverted, not on main; no code to replay). Judged from the author's table. NEEDED: weak (1 market, -16.36, <100 units), agreed. ENHANCES: no. 4 variants, all negative TRAIN and TEST, TEST CI excludes 0 on the negative side for 3 of 4; direction is consistent and plausible (taker fee + slip on a mean-reverting book). Consistency check: TRAIN+TEST baseline 148.3+72.5=220.8 on 58 files vs 068's active_only +210.96 on 59 files: same order, differing file set. Fill-model/+1 tick moot (can only worsen). SAFE: nothing shipped. REGIME: 58 files over about 11 days, NFL/NBA-heavy (Christmas NFL dominates active_only wins, see SKEPTIC 12-26); the rejection does not depend on it.
- VERDICT: CLEAR (rejection sound; no promotion).
## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-28 03:55 UTC): harness-only, nothing shipped, need weak (1 market, <100 units), Analyst already REJECTED; Skeptic 06:50 CLEAR (rejection sound). Final: REJECT.

## 8. Post-deployment review
- n/a
