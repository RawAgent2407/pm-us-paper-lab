# 008 Run 7 pooled re-check + 4 new research specs (no code change)

Status: REJECTED (no change to main)
Author: analyst   Date: 2026-12-16 00:30 UTC   Touches: nothing (data branch only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
New fill runs since pass 4: 1797339540 (run 6) and 1797359662 (run 7, job 49545513072 ends 18:34). Run 7: base -8.28 (187 fills), champion = no_live -3.60 (60 fills), no_live_active -9.99 HALTED (7 fills), active_only -7.45 HALTED, x_no_sports -2.12, x_boring -1.94, x_band -2.37, x_crypto +0.19 (6 fills), x_swing_mom -5.29 HALTED. Run 6: champion -1.60, nla -0.33, active_only -2.21, base -7.97.
Pooled over all fill runs (summed arm P&L): base -38.59, champion -13.59, nla -8.36, active_only -30.40. Per-market paired vs champion (units = file x market, bootstrap 90%, 3000 resamples):
- no_live_active: 95 units, diff +5.22, CI [-16.3,+21.8]. The earlier "CI excludes 0" (007: +10.35, [+1.98,+20.57]) is GONE; run 7 nla lost -9.99 (halted) on 7 fills in one market.
- active_only: 138 units, diff -16.81, CI [-45.7,+9.2]. Inconclusive/negative; halts in runs 2,3,7.
Loss pocket: every arm loses; fees (base 4.49 of -7.97 in run 6) plus a few single-market blowups. No new pocket explaining >=10% that an existing arm does not already address. Forward x_ arms have 1 run each (<100 units): x_no_sports/x_boring/x_band beat champion by +1.5..+1.7 in run 7 only, not evidence.
Four new research specs (event-group cap, sibling overround gate, fill cooldown, latency realism): each addresses tail/adverse effects, but rec has no trade side or book sizes, so adverse-tick and delay tests cannot be run, and no pocket is quantified. Spec 3 (overround gate) data is in rec but only 1 run overlaps.

## 2. Change
None. No main commit; existing arms trivially byte-identical.

## 3. Evidence it helps
Not run as a change. No train/validate split possible (single weekend regime, <100 independent units). 2 comparisons, no variants tuned.

## 4. Alternatives
(a) Do nothing (chosen). (b) Implement overround gate x_ arm: rejected, no loss pocket quantified and arm cap 8 already full. (c) Promote nla: rejected, CI spans 0 and halted in run 7.

## 5. Risks and rollback
None, no code.

## 6. Independent cross-check (SKEPTIC)
2026-12-16 00:40 UTC. Recomputed from results/*.json (7 files). 1 NEEDED: no code change, nothing to need. Pooled totals match author exactly (base -38.59, champion -13.59, nla -8.36, active_only -30.40). 2 ENHANCES: paired diffs reproduce: nla 95 units +5.22 CI [-16.6,+21.3] (author [-16.3,+21.8], seed noise); active_only 138 units -16.81 CI [-45.2,+9.3]. Ex top-3 units nla is -2.26, so the +5.22 is outliers; the 007 'CI excludes 0' claim is indeed dead. Adverse-tick/5s-delay/LOMO/leave-day-out still impossible (no side/size in rec; one weekend). 3 SAFE: main unchanged (f0cdc79), no code, nothing to replay. Hand-derivation of 2 markets not possible (no fill log). 4 REGIME: 6 fill runs, one weekend, NFL-futures-heavy; halts in 4 of 6 active_only runs and nla run 7 (-9.99 on 7 fills, one market). Extra observations: x_fillcap and x_poscap are identical to champion (-3.60) in run 7, i.e. zero-effect arms burning the 8-arm cap; 14 arms exist vs cap 8. Rejection is sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
2026-12-16 00:55 UTC. REJECT (no code, nothing to promote). (a) Needed: no pocket quantified. (b) Enhances: nla vs champion 95 units +5.22 CI [-16.6,+21.3] spans 0, halted in run 7; active_only negative. (c) Skeptic CLEAR and recomputation matches. (d) No code, no risk-limit change. 4 new specs stay unimplemented (rec lacks side/size; arm cap 8 full). Champion unchanged.

## 8. Post-deployment review
n/a.
