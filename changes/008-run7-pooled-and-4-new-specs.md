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
Pending.

## 7. Decision (MANAGER)
Pending.

## 8. Post-deployment review
n/a.
