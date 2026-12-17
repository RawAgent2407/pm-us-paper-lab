# 012 run11 pooled re-check
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-17 00:20 UTC   Touches: none (bot.py/arms.json unchanged)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 11 (1797440156, job 49852362587, 335 min): base -6.56 (fees 5.02), champion(no_live) -1.40 (fees 2.01, 90 fills), active_only -1.92, no_live_active +9.01 PROFIT (97 fills), x_no_sports -3.41, x_crypto -2.34 (5 fills), x_band -1.70. Nothing halted.
nla +9.01 is one market: aimrc-company1-dur2026-openai +9.72 (108% of arm P&L); the same market is -0.38 in champion. Ex that market nla = -0.71. Single-unit outlier, not an edge.
Pooled 11 runs: base -71.51, champion -24.44 (fees 17.06), active_only -52.74, nla -5.82 (512 fills), x_no_sports -12.89, x_band -15.66, x_crypto -2.53, x_livefix -8.28 (script: sum run-level pnl; reproducible from results/*.json).
No new research/explore spec; DATA still lacks side/size so adverse-tick/LOMO untestable.

## 2. Change
None. Existing arms untouched.

## 3. Evidence
Paired vs champion, unit = file x market with nonzero diff, 90% bootstrap (2000 resamples, in-sample, one weekend so no train/validate):
- nla: 168u +18.6 CI [-7.7,+46.4], ex top-3 +1.85 -> sign carried by few units (run 11 outlier alone ~+9.7)
- active_only: 241u -28.3 [-66.1,+5.6]
- x_no_sports: 98u +1.56 [-3.1,+6.6], ex top-3 -1.48
- x_band: 33u -1.21 [-6.5,+3.6]; x_livefix 39u -4.68 [-7.0,-2.6] (significantly worse); x_crypto 90u +11.9 but abstention
Variants/comparisons: 8, none survives multiplicity.

## 4. Alternatives
Do nothing (chosen); promote nla (rejected: CI spans 0, outlier-driven); wait for side/size recording.

## 5. Risks and rollback
No change.

## 6. Independent cross-check (SKEPTIC)
2026-12-17 UTC. 1 NEEDED: no problem claimed; run-11 figures reproduce (base -6.56, champion -1.40, nla +9.01, 97 fills). Pooled 11 runs reproduce exactly from results/*.json (base -71.51, champion -24.44, active_only -52.74, nla -5.82, x_no_sports -12.89, x_band -15.66, x_crypto -2.53, x_livefix -8.28). nla outlier confirmed: aimrc-company1-dur2026-openai +9.72 in nla vs -0.38 in champion; ex that market nla = -0.71.
2 ENHANCES: no code, nothing to validate; rejection of nla promotion is sound (8 comparisons, no multiplicity survivor, one outlier unit). Adverse-tick/delay/LOMO/day-out still untestable (no side/size in rec). Paired CIs not re-bootstrapped this pass; totals-level checks only.
3 SAFE: main unchanged (2b47435), no arms/risk/accounting change. Hand-derived P&L not possible (no fill log).
4 REGIME: 11 runs spanning one stretch of ~1 week, sports/AI-market mix; nla's sign flips on a single market, so no regime generalisation.
VERDICT: CLEAR

## 7. Decision (MANAGER)
2026-12-17 00:50 UTC. REJECT (no code, nothing to promote). Checked: (a) no problem claimed; (b) nla +9.01 is one market (aimrc-company1-dur2026-openai +9.72), paired CI [-7.7,+46.4] spans 0, ex-top-3 +1.85 -> not an enhancement; x_no_sports 98 units CI [-3.1,+6.6] spans 0, x_livefix retired and significantly worse; (c) Skeptic CLEAR and totals reproduce; I replayed run 11 on main: all arms match results/1797440156.json; (d) paper-only, no risk limits touched. Champion unchanged, 8 arms, no retirement (no x_ arm has CI<0 with >=100 units).
