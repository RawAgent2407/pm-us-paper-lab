# 066 asklow_win_s: no BUY while the ASK is at its W-second low (arm x_ao_newlow_asklow300)

Status: IMPLEMENTED (forward-test only, weak evidence)
Author: analyst   Date: 2026-12-27 UTC   Touches: bot.py (default-off param asklow_win_s, Engine.asks deque), arms.json (+x_ao_newlow_asklow300)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Same tail as 065: active_only / x_ao_newlow300 halt on single falling games (worst file on 57 rec: x_ao_newlow300 TEST worst -23.1; active_only -25.5). x_ao_newlow300 still +293.8 pooled but TEST-half worst runs are -19..-23. Run 58 live: base halted -10.28; ao -1.97, newlow300 -1.81. Source spec: research/20261227-ask-fresh-low-buy-skip.md (Researcher pass 42 #1, pass 43 forward read).

## 2. Change (exactly what)
- `asklow_win_s` default 0. If >0 and market allowed, BUY blocked when current ask <= min ask over previous W s (exits unchanged); per-slug (t,ask) deque 1000 s, mirror of newlow. Arm x_ao_newlow_asklow300 = x_ao_newlow300 + asklow_win_s 300. Risk limits untouched.
- Existing arms byte-identical, 57 rec files (1 truncated skipped), per-file lists equal before/after code: base -401.6638/-401.6638; no_live -160.5507/same; active_only +224.7562/same; no_live_active -56.0175/same; champion +24.9736/same; x_fav80 +37.0461/same; x_fav85 +32.5162/same; x_fav_dip +45.3240/same; x_ao_newlow300 +293.7654/same.

## 3. Evidence it helps (own re-implementation, 57 files, halting engine, per-file sum USD, fees incl.)
- Split by file order 28/29; W=300 fixed by spec, nothing tuned (2 cells: stacked, standalone).
- x_ao_newlow300 + asklow300 vs x_ao_newlow300: TRAIN -30.6 (WRONG sign); TEST +70.1, paired 90% CI [-5.2, +151.5] (spans 0), files up/down 24/5, TEST abs +145.9 -> +216.0, worst TEST -23.1 -> -19.0, ex-top3 TEST +1.9 (gain is 3 files), last-10 files +0.95.
- active_only + asklow300 vs active_only: TRAIN -37.8; TEST +111.8 CI [+37.7,+185.9], 21/8, worst TEST -25.5 -> -19.1, ex-top3 +48.9, last-10 +28.7.
- Not run: +1 tick penalty, leave-one-market-out, queue-credit stress (researcher: qc .25 still positive +79). Fresh forward: researcher 2 files same sign, tiny.
- Gate (TEST>0, worst TEST no worse) met; but TRAIN negative and stacked CI spans 0 => weak. Shipped only as zero-risk forward test.

## 4. Alternatives
- Do nothing: no harm, tail stays. Standalone arm on active_only: stronger CI but duplicates active_only; stacked chosen as it tests the incremental claim. W900: researcher found weaker, not retested.

## 5. Risks and rollback
- Selection / 3-file concentration / negative TRAIN. Revert = delete arm line (param inert). Arms 10/14.

## 6. Independent cross-check (SKEPTIC)
- NEEDED? Partly. Tail is real but the same 065 tail (halts on falling games); 065 arm already cut it. Incremental need unproven.
- ENHANCES? Weak. Independent per-file replay of main 0f20e39 (57 files, 1 truncated skipped): stacked vs x_ao_newlow300 TRAIN -30.6 / TEST +70.1 (matches author exactly), full +39.6, files up/down 39/17, ex-top3 FULL -28.6 (top3 = +36.0/+19.4/+12.8), leave-one-file-out min +3.6. vs active_only: +108.6, TRAIN -44.2, TEST +152.8, ex-top3 +7.1. Stacked pooled +333.33, worst single file -42.2 (a TRAIN file; author only quoted worst TEST). TRAIN negative, gain is 3 files, 2-3 cells on one split, no day-out, +1 tick / 5s delay / queue-credit not re-run by author or me (prior 065 stress showed active_only family negative in strict fill models). Not evidence for promotion.
- SAFE? Yes. Replayed all 8 pre-existing arms per file at dd99cad vs 0f20e39: 0 differing files, pooled sums identical (base -401.66, active_only +224.76, champion +24.97, x_fav80 +37.05...). New params default-off, no risk-limit/accounting change; deques bounded 1000 s. Hand P&L of 2 markets not redone this pass (engine accounting untouched by diff).
- REGIME: pooled recs are dominated by a few weekend/sport events (Christmas NBA/NFL, boxing); 3 files carry the incremental gain.
- Forward test only: no promotion/rotation of this arm on current evidence; needs >=100 forward units and positive ex-top-3 before MANAGER may promote.
VERDICT: CLEAR (forward-test arm only; any promotion requires new evidence)

## 7. Decision (MANAGER, 2026-12-27 18:55 UTC)
- APPROVE forward test only, no promotion. Needed: partly (same tail as 065). Enhances: weak (stacked TEST CI [-5.2,+151.5] spans 0, TRAIN -30.6 wrong sign, ex-top3 full -28.6, gain = 3 files). Skeptic CLEAR, reproduces exactly. Safe: existing 8 arms byte-identical, default-off param, no risk-limit change. Arms 10/14. Needs >=100 forward units and positive ex-top-3 before any promotion.

## 8. Post-deployment review
- Manager 2026-12-28 06:55 UTC: first forward read run 60 (id 1798411889): -8.99 on 193 fills (halted, LOSS). Same run: active_only -18.78 (125), parent x_ao_newlow300 -28.98 (135). So it beat its controls by +9.8/+20.0 on ONE run (direction matches prediction) but is an absolute loss. HOLD, not CONFIRMED; retire if runs 60-62 sum < -3 and it does not beat active_only; no promotion.
