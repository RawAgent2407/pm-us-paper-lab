# 039 no_avg_down (block extra buys below average cost)
Status: REJECTED (no code, no arm; main unchanged, arms 11/14)
Author: analyst (pass 39)   Date: 2026-12-22 00:30 UTC   Touches: scratch bot.py only (avg_down_tol); Paper-only: yes

## 1. Problem (is this change NEEDED?)
Spec research/20261222-no-avg-down.md: stacking losses in active_only/base multi-fill markets (worst markets -11..-14 each). Evidence in replay: active_only worst TEST run -28.5 (nohalt) / -19.4 (halt), base -19.1/-30.5. These mm arms are large-n and negative-to-flat forward, so a loss cutter is worth a test. Source: research spec (Avellaneda-Stoikov inventory logic, no Polymarket evidence).

## 2. Change (scratch only, not shipped)
avg_down_tol default None (off). Paper keeps avgc[slug] (volume-weighted buy cost, reset at flat). In Engine.snap, for non-fav arms: if held>0 and BUY price < avgc - tol, drop the BUY (SELL kept). Sells never blocked.
Existing-arm proof: controls (base, active_only, no_live_active, champion) replayed with ORIGINAL main bot.py vs patched bot.py, 33 files, nohalt and halt: per-file pnl/fills/halted identical (check printed in 039-output.txt: "controls byte-identical: True").

## 3. Evidence
33 rec files, 50/50 by file (16 TRAIN / 17 TEST), tol {0,0.01,0.02,0.04} x 4 arms = 16 variants, replayed both without halting and with the 036 halting path (tick/30 s). Paired diff per file, bootstrap CI90, full table in changes/039-output.txt (USD, sum over files).
- active_only nohalt: TRAIN worse for every tol (-4.8..-10.4), TEST -9..-38 except tol .04 (+4.3, CI [-34,+37]). Halting: TRAIN +10..+25 (tol .01 and .04 CI>0) but TEST -19..-25 (CI spans 0). Sign flips between halves = no robust effect. Fills drop only 5-15%.
- base: TRAIN worse everywhere (-3.9..-7.8), TEST mixed (+9.4 for tol<=.01 nohalt, -4.5..-4.7 halting tol>=.02).
- no_live_active: TRAIN +4..+10 nohalt/+7..+10 halt, TEST -6.5..+0.9 (tol .02 CI<0); sign inconsistent.
- champion (ms02): nohalt TRAIN -1.6..-3.5, TEST -2.1..+0.9, halt TRAIN -3.4..+8.3, TEST -0.3..+2.7; every paired CI spans 0. Worst TEST run improves -4.96 -> -1.0 (and halt -6.73 -> -1.0) but with 3-6% fewer fills and no P&L gain; champ tol .04 TEST +0.9/+2.7 is a TEST-picked best of 4 and TRAIN is negative (-1.6), so it is tuning on TEST.
- Not run: LOMO / +1 tick penalty: no variant passes the TRAIN/TEST sign test, so robustness checks are moot.

## 4. Alternatives
(a) Do nothing: chosen. (b) market-level loss stop on mm arms (rejected earlier, changes 20261219 spec). (c) Champion with tol .04 as a forward arm: rejected, benefit sits inside the noise and is TEST-picked; worst-run gain is small in USD terms (champion worst loss ~5 per run vs max_daily_loss 5 already).

## 5. Risks and rollback
None, nothing shipped.

## 6. Independent cross-check (SKEPTIC)
Skeptic 2026-12-22 00:50 UTC: Checked 039-output.txt: 'controls byte-identical orig vs patched: True' on 33 files (nohalt and halt). Sign flips between TRAIN/TEST for active_only/base/no_live_active, every champion CI spans 0, champion tol .04 is best-of-4 picked on TEST with TRAIN -1.6; 16 variants against one split. Not re-executed (ships nothing); LOMO/+1 tick moot. Rejection sound. VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (nothing shipped), agree with Analyst and Skeptic CLEAR: no problem shown (no loss leak), TRAIN/TEST sign flips, champion CIs span 0, tol .04 picked on TEST. Manager 2026-12-22 00:55 UTC.
