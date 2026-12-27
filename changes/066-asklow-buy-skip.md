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
- pending. Please recompute stacked vs x_ao_newlow300 per file incl. +1 tick and ex-top3; script analyst scratch (run.py per-file Engine replay).

## 7. Decision (MANAGER)
- pending

## 8. Post-deployment review
- pending, judge after >=100 forward units.
