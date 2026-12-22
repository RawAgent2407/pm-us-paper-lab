# 041 big-print-pause (bigprint_q / bigprint_pause_s): pause BUYS after a large print at/below bid
Status: REJECTED
Author: Analyst   Date: 2026-12-22 06:30 UTC   Touches: none on main (scratch Engine subclass only)   Paper-only: yes

## 1. Problem
- Loss to cut: champion worst run -10.1 (halting replay), 34 rec files; adverse fills after big sell prints. Source: research/20261222-big-print-pause.md (Researcher prototype, 17/17 split, no CIs, flagged fills rising 608->712).
- Evidence is thin: champion has 245+363 fills halting; total champion P&L over 34 files is only +33 USD, so any filter is judged on a few dozen USD.

## 2. Change (tested offline only, no code on main)
- Scratch subclass of bot.Engine (changes/041-bigprint.py): allowed() returns False for arm/market until now+pause after a print with qty>=bigprint_q and price<=best bid. Exits unaffected. Per-arm block dict.
- Controls (x_ctl) are the unmodified engine path (bq=0): no existing arm touched; no main change so byte-identity is trivial. Output: changes/041-output.txt.

## 3. Evidence
- 34 files, 50/50 time split (first 17 TRAIN / last 17 TEST), nohalt and halting (30 s tick) replay, arms champion/no_live_active/base/active_only, q {100,300} x pause {300,900} s = 16 variants, nothing tuned (all reported). Paired 90% bootstrap CI over per-file diffs (units = files).
- champion TEST nohalt: ctl +18.37 -> q100/300 +16.15 (d -2.2 [-10,+4]), q100/900 +12.5, q300/300 +18.36 (d 0), q300/900 +17.6. All <= control. TRAIN +3.7..+7.8 (q100/300 CI [+0.1,+18.1]) does NOT carry to TEST.
- champion TEST halting: ctl +16.61 (worst -6.73) -> q100/300 +19.17 (d +2.6 [-8.4,+15.4], worst -1.23); q100/900 +15.3 (worst -1.23); q300 variants +14.0..+14.8 (worst unchanged -6.73). Only q100 improves worst run; P&L gain not significant.
- no_live_active TEST nohalt worse in all 4 (d -1.8..-10.6; q100/900 CI [-20.5,-2.1]); halting mixed (-6.7..+0.4).
- base worse in TRAIN everywhere (d about -23 [-55,-2]); active_only destroyed (nohalt TEST +113 -> -41..-73; halting TRAIN -6 -> -41..-61). Fills fall 30-85%.
- Fill count "rise" noted by Researcher is a halt-timing artefact: nohalt champion fills 276->361 in TRAIN also rise (blocking a market for a while lets the arm re-enter later at different quotes); not investigated further since P&L does not pass.
- Rule from spec/prompt: ship only if TEST P&L > 0 AND both halves >= control AND worst run no worse. champion q100/300 halting passes TEST>0 and worst run, fails nohalt TEST (-2.2) and CI spans 0. Fails the both-halves rule.
- Not run (rejected earlier): leave-one-market-out, +1 tick penalty.

## 4. Alternatives
- Do nothing (chosen). Champion already positive; gain on TEST is within noise.
- Champion-only q100/300 as forward arm: rejected, 16 variants tried, one cell of 8 passes.

## 5. Risks and rollback
- n/a (no code). Filter is toxic for live/ao-type arms (kills 60-300 USD of TEST edge).

## 6. Independent cross-check (SKEPTIC)
- Checked 041-output.txt vs section 3 (not re-executed; ships nothing): champion nohalt TEST ctl +18.37 -> q100/300 +16.15 (d -2.2 [-10.1,+4.4]), q300/300 -0.02; TRAIN gain (+7.8 [+0.1,+18.1]) does not carry. nla/base/ao worse. The one halted-TEST positive (q100/300 +2.6 [-8.4,+15.4]) is 1 of 16 variants, CI spans 0: multiple-testing noise. Fill increase (276->361) is an artefact, unexplained. Rejection sound. Regime: 34 files, one window, NFL/NBA.
VERDICT: CLEAR (rejection)

## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-22 06:55 UTC), agree with Analyst and Skeptic CLEAR: champion TEST nohalt -2.2 vs control, CI spans 0; 1 of 16 variants passes; kills active_only edge. No code on main.

## 8. Post-deployment review
- n/a
