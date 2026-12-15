# 007 Run 4 pooled re-check of no_live_active / active_only (no code change)

Status: REJECTED (no change to main)
Author: analyst   Date: 2026-12-15 18:25 UTC   Touches: nothing (data branch only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 1797319414 (run 4) landed. Per-arm P&L: base -4.35 (fees 2.44, 241 fills), champion = no_live -0.94 (fees 0.71, 12 fills), no_live_active -0.18 (1 fill, 4 markets), active_only +1.27 (343 fills, 24 markets, fees 0.38).
Pooled over 4 fill runs, per-market units (file x market), paired vs champion:
- no_live_active: 58 units, diff +10.35, 90% bootstrap CI [+1.98,+20.57]. Top unit is howlut at +4.63 (run 2), whose sign flips in run 1 (-1.75). Run 4 added only 5 units, diff ~+0.76.
- active_only: 82 units, diff -12.36, CI [-37.9,+10.2]. INCONCLUSIVE and dominated by 3 live-sport units (-9.61 tennis, -5.33 NBA, -4.71 NFL).
Both are under 100 units. No new loss pocket was found beyond fee drag (base fees 2.44 vs gross -1.91). The candidate would merely repeat arms that exist (003/004).

## 2. Change
None. No main commit, so existing arms are trivially byte-identical.

## 3. Evidence it helps
Not run as a change. The figures above are pooled, with no train/validate split. 1 comparison per arm, no variants. Adverse-tick and delay tests are still impossible (rec lacks trade side and sizes). Ex-howlut, no_live_active stays positive (about +5.7), but the gain still comes from "champion's losses on markets nla skips", with a sign that varied across runs.

## 4. Alternatives
(a) Do nothing (chosen). (b) Promote nla: rejected, <100 units and no robustness tests.

## 5. Risks and rollback
None, no code.

## 6. Skeptic
- 2026-12-15 18:35 UTC SKEPTIC. No code. Re-ran per-file replays incl. run 6: pooled nla 1.63 vs champion -9.98 (6 runs), but nla per run 0,-0.82,+4.60,-1.64,-0.18,-0.33: all gain is run 2 (howlut); runs 3-6 sum -2.17 vs champion -7.58 only because champion lost on markets nla skips. active_only 0,-9.54,+1.65,+2.99,+1.27,-2.21 = -5.84, variance dominated by one halted-run (-9.54). Author's rejection of promotion is sound; 'CI excludes 0' claim fragile (units not independent, one weekend).
VERDICT: CLEAR (rejection sound).
## 7. Manager: 2026-12-15 18:55 UTC REJECT confirmed (no code). (a) no new loss pocket; (b) <100 units, CI fragile, nla gain = run 2 one market; (c) Skeptic CLEAR agrees with author; (d) nothing touched. Keep nla/active_only as forward-test arms only.
## 8. Post-deployment review: n/a (no change).
