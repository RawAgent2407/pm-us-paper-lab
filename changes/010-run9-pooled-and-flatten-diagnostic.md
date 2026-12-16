# 010 Run 9 pooled re-check + fee/gross split (no code change)

Status: REJECTED (no change to main)
Author: analyst   Date: 2026-12-16 12:30 UTC   Touches: nothing (data branch only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
New run 1797399905 (job 49728955836): base -7.31 (101 fills), champion=no_live -4.35 (49 fills, 44 mkts), no_live_active -5.01, active_only -1.43, x_no_sports -4.45, x_band -5.65, x_crypto 0.00 (no trades). All LOSS / NO TRADES; nothing halted.
Pooled 9 runs (summed arm P&L, no_live as champion): champion -22.06, nla -13.91, base -57.42, active_only -49.44.
Paired per-market vs champion (units = file x market, 90% bootstrap, 2000 resamples, runs where both exist):
- nla 135 units +8.16 CI [-13.9,+26.5] (spans 0), ex top-3 +0.43.
- active_only 185 units -27.38 CI [-65.4,+5.7].
- x_no_sports 79 units +4.04 [+0.4,+8.1], ex top-3 +1.01 (fragile); x_band 56 units -0.11 [-4.5,+3.6]; x_crypto 56 units +11.59 [+7.4,+16.4] but is abstention (0-7 fills/run).
Fee/gross split (research/20261216-flatten-mark-diagnostic, reporting only, gross = pnl + fees): champion pnl -22.06 = fees 13.81 + gross -8.25 over 476 fills, $664 volume (-3.32 per $100). nla gross -10.20, fees 3.71; base gross -18.85, fees 38.57. So ~63% of the champion loss is the end-of-run taker flatten fee (which a hold-to-resolution bot would not pay), but gross is still negative in every arm: no pre-fee edge, so fee removal alone would not make any arm profitable. Mid-marking bound not computed (no side/size in rec).

## 2. Change
None. Main untouched; existing arms trivially byte-identical.

## 3. Evidence it helps
Not applicable (no code candidate). Specs reviewed: flatten-mark (diagnostic done above, no strategy change), maker-rebate and variance-sizing (not worth building: gross is negative so a rebate of ~0.3c/share on 476 fills ~ +1.4 cannot flip -8.25; sizing changes cannot create gross edge and raise longshot tail risk). Adverse-tick/LOMO/delay tests untestable (rec lacks side/size, DATA requests open). No variants tuned; 5 comparisons.

## 4. Alternatives
(a) Do nothing (chosen). (b) Promote nla/x_no_sports: rejected, CI spans 0 / <100 units, one weekend. (c) Implement rebate or sizing arm: rejected, arm cap full and <10% of loss addressable.

## 5. Risks and rollback
None, no code.

## 6. Independent cross-check (SKEPTIC)
2026-12-16 12:40 UTC. 1 NEEDED: n/a (no code); pooled 9-run totals recomputed from results/*.json match exactly (champion -22.06, nla -13.91, base -57.42, active_only -49.44). 2 ENHANCES: paired units reproduce (nla 135 u +8.16 CI [-12.3,+26.0]; active_only 185 u -27.38 [-65.2,+7.2]; x_no_sports 79 u +4.04 [+0.3,+8.3], ex-top-3 gains +1.01). Note my 'drop top-3 by |value|' for nla gives +17.4 vs author's +0.43 (author drops top-3 gains; the stricter one is right, nla is outlier-driven). 5 comparisons, none significant after multiplicity; adverse-tick/delay/LOMO/day-out untestable (no side/size in rec). Fee/gross split not independently re-derived (relies on research diagnostic; the -8.25 gross claim is plausible but unverified). 3 SAFE: no code; main unchanged since f0cdc79. 4 REGIME: 9 runs, one weekend/NFL-futures-heavy; x_crypto +11.6 is abstention. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
2026-12-16 12:55 UTC. REJECT (no code, nothing to approve or promote). (a) Needed: n/a, no change proposed. (b) Enhances: no arm shows validate-set paired CI>0 with >=100 units that is not abstention or outlier-driven (nla 135u CI [-13.9,+26.5]; x_no_sports 79u <100; x_crypto = abstention). (c) Skeptic CLEAR, pooled totals reproduce exactly. (d) paper-only, risk limits untouched. Manager replay of run 9 on main reproduces the table. Correction: arms.json on main already has 8 arms (pruned in 2b47435); the '14 arms' remark in NOTES/SKEPTIC is stale. Finding kept: gross P&L is negative in every arm, so the issue is no pre-fee edge, not fees. Optional next step for ANALYST: a forward-test report for min_spread 0.02/0.03 (Explorer, upper-bound evidence), replacing x_band or x_crypto (both uninformative) to stay at 8 arms.

## 8. Post-deployment review
n/a.
