# 040 bid-downtrend gate (drop_max / drop_win_min) for mm arms
Status: REJECTED
Author: Analyst   Date: 2026-12-22 03:40 UTC   Touches: none on main (scratch patch only)   Paper-only: yes

## 1. Problem
- Open item "bid-uptrend gate": mm arms buy into falling mids (adverse selection). ROTATION newest = KEEP (run 1797888203, x_fav90 +0.49, 1 fill), normal pass, loss-cutting for mm arms. Evidence of need: base TRAIN -79.4 / TEST -133.1, no_live_active -15.4/-13.3, champion worst run -4.96. Source: research/20261214-toxicity-cooldown.md (untested as a mid-drop gate; 001 rejected the older cooldown form).

## 2. Change (scratch only, not shipped)
- Param drop_max (default 0 = off), drop_win_min: block BUYs (exits still allowed) when mid fell >= drop_max over drop_win_min minutes (uses Engine.mids). Controls byte-identical orig vs patched on all 34 rec files, nohalt and halting (30 s tick): True (040-output.txt).

## 3. Evidence
- 34 rec files, 50/50 time split (17/17), 4 arms (active_only, base, no_live_active, champion = skip_live+min_spread .02) x 6 variants (drop .02/.03/.05 x win 10/30 min) = 24 variants, nohalt and halt. Paired file-level 90% bootstrap CI in 040-output.txt.
- champion halted TEST: ctl +16.61; every variant lower (-0.6..-7.5 diff, CIs span 0). Nohalt TEST: all 6 lower (-2.6..-9.2). Train gains (+9..+14, CI spans 0) do not carry to test.
- active_only: TRAIN -23..-50 vs control, nohalt TEST -94..-119 (kills the arm's P&L), halting TEST diffs span 0 widely.
- no_live_active: halting TEST worse -2..-11 (CI<0 on 4 of 6).
- base: TEST improves +6..+23 halted (CI spans 0) but TRAIN worse -14..-22; sign flips and base stays deeply negative (-124..-138).
- LOMO/+1 tick not run: no variant passes the primary TEST criterion.

## 4. Alternatives
- Do nothing (chosen): champion control beats every gated variant on TEST.
- Longer/shorter windows or sizes: 24 variants already tried, none consistent; more would be snooping.

## 5. Risks and rollback
- None: no code on main; arms stay 11/14.

## 6. SKEPTIC
- Checked 040-output.txt vs section 3 (not re-executed; ships nothing): ao TEST nohalt ctl +113.3 -> all 6 variants +19..-5 (d -89..-119), TRAIN -15..-27 vs +24; base halted TEST gains (+6) not paired with TRAIN (-14..-22) = sign flip. 24 variants on one split, no variant passes. Problem real (base -79/-133) but base is not the champion. Rejection sound; no code on main, nothing to break. Regime: 34 files, one ~4-week window, NFL/NBA-heavy.
VERDICT: CLEAR (rejection)

## 7. Decision (MANAGER)
(pending)

## 8. Post-deployment review
n/a
