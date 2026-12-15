# 003 no_live_active (skip_live + min_recent_trades=3) vs champion
Status: REJECTED (as a code change; INCONCLUSIVE as evidence)
Author: analyst   Date: 2026-12-15 UTC   Touches: nothing (arm `no_live_active` already exists in arms.json; no bot.py change)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 1797279170 (335 min) is new. Champion -2.25 (fees 2.35, 45 fills, 21 market-units); base -7.44. no_live_active +4.60 (41 fills, 8 units); active_only +1.65 (160 fills, 12 units). Run 1797259046: champion -0.85, no_live_active -0.82, active_only -9.71 (HALTED live, one market aec-atp-leoros -9.61).
Concentration: no_live_active run-2 +4.60 is +4.63 from ONE market (apdc-trumpadmin-2026-howlut); the other 7 units sum -0.03. Pooled paired diff (no_live_active - champion per market, 36 units, 2 runs) = +6.88; run1 +0.03, run2 +6.85.

## 2. Change
None. The candidate is already a forward-test arm, so no new x_* arm or bot.py edit is needed (existing arms untouched, replay unchanged by construction).

## 3. Evidence it helps
Only 2 fill-bearing runs / 36 paired units (<100). No train/validate split possible (n=2 files). Paired bootstrap 90% CI of total diff: [-0.12, +15.74], spans 0. Leave-one-market-out range of diff: +2.25..+8.63 (sign survives only because howlut is positive for both; but 6.85 of 6.88 comes from run 2, mostly the one market). Variants tried: 1 (this pair). +1 tick adverse penalty not run (needs book sizes/trade side, not recorded).

## 4. Alternatives
- Do nothing (chosen): keep forward-testing no_live_active; it costs nothing.
- Promote no_live_active now: rejected, one-market-driven, CI spans 0.

## 5. Risks and rollback
n/a (no change).

## 6. Independent cross-check (SKEPTIC)
Recompute per-market diffs from results/1797259046.json and 1797279170.json. Check howlut exclusion (-0.03 for the other 7 units).
## 7. Decision (MANAGER)
## 8. Post-deployment review
