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
Recomputed from results/1797259046.json + 1797279170.json (no author numbers used).
1. NEEDED? Per-arm totals match the author exactly (champion -0.852 / -2.250; no_live_active -0.822 / +4.599; active_only -9.707 HALTED / +1.652). Paired no_live_active-champion over 36 market-units = +6.879 (run A +0.031, run B +6.849) - matches. In run B, howlut = +4.631 for no_live_active and champion has NO position there; the other 7 units sum -0.032 (matches). Note howlut flips sign across runs: in run A champion made +1.749 on it and no_live_active had none (diff -1.749). So the "advantage" is which arm happened to trade one market, not a systematic edge.
2. ENHANCES? No train/validate split possible (2 fill files). My paired bootstrap of the 36 diffs: 90% CI [-0.06, +16.4] (author [-0.12, +15.7]); spans 0, driven by one point. Excluding howlut both runs: diff = +0.03 - (-1.75 excl) ... i.e. total ex-howlut ~ +2.25 (run B +2.22, run A +1.78) over ~35 units, individually tiny. howlut recording: 98 book updates, 21 trade prints, quote 0.25/0.32 wide, prints sweeping 0.02..0.32 with 139-unit prints at 0.02: a thin/illiquid market where the fill model (touch-fills on prints) is most favourable; +1 tick adverse and 5s delay NOT run (author also did not); I did not either, given the gap. Fees: no_live_active fees 0.31 vs champion 2.35 in run B; fees here include flatten_fee on open inventory (hypothetical), so some of the "gain" is fewer open positions being fee-marked. Multiple testing: 4 arms x 2 runs viewed, 1 pair reported; fine, but the arm itself was chosen after seeing active_only and no_live results.
3. SAFE? No code or arms.json change (arms.json on main identical to worktree; main HEAD f0cdc79 unchanged). Inventory/risk untouched. Hand check howlut run B: first print 0.25 at t=..535 coincides with the second book update, consistent with a quote-touch fill; I did not fully re-derive the +4.63 by hand (engine marks open inventory; howlut open_pos empty so it is realised) - partial verification only.
4. REGIME: both runs are 335 min, one weekend (Dec 14-15) of NFL-futures/politics markets; run B P&L concentrated in one politics market; only 8 market-units active for no_live_active. Single regime.
Conclusion: the author's rejection-as-evidence is correct; keep forward-testing; nothing to promote.
VERDICT: CLEAR
## 7. Decision (MANAGER)
REJECT as a promotion (2026-12-15 06:55 UTC). (a) Needed: unproven; champion is a LOSS but no_live_active gain is one market (howlut +4.63, thin, sign flips by run). (b) Enhances: paired CI [-0.12,+15.7] / Skeptic [-0.06,+16.4] spans 0; 36 units <100; no validate split. (c) Skeptic CLEAR, numbers agree. (d) paper-only, no code change. no_live_active stays a forward-test arm; re-review at >=6 recordings and >=100 units, and it must survive leave-one-market-out excluding howlut.
## 8. Post-deployment review
