# 052 inv_taper (soft inventory size taper)
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-23 18:40 UTC   Touches: none (script changes/052-inv-taper.py, output 052-output.txt)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Champion worst run is -10.1 (TRAIN) / -6.7 (TEST) in 41 rec files; total champion P&L +28 so a tail trim is worth at most a few $. Idea: research pass 27 #1 (qty *= 1 - k*held_usd/max_pos_usd, drop if <1). ROTATION newest = KEEP (no trades), so this is the no-idle-pass item.

## 2. Change (exactly what)
Not implemented. Tested via strategy wrapper in the script only; bot.py and arms.json untouched, so existing arms are trivially byte-identical.

## 3. Evidence
Split 20 train / 21 test files by time (41 files), halting 30 s tick, wrapper on bot.strategy, k in {.5,.8,1.0}, 2 bases x 3 variants = 6 variants. Output: changes/052-output.txt.
- champion (skip_live, ms .02): TEST +10.25 -> +11.5..+13.1; paired d +1.3..+2.8, 90% CI [-2.8,+8.7] (spans 0); worst TEST -6.7 -> -4.6..-5.0; with +1 tick penalty d +2.5..+4.2, CI spans 0.
- x_sprsz05 base (the arm actually forward-testing the champion lever): TEST +16.3 -> +13.9..+15.1; d -1.2..-2.4, k=.8 CI [-5.0,-0.3] (significantly worse); worst run no better (-5.6 -> -5.4..-6.4).
- Gains vanish once the spread-size lever is present; the taper is substituting for part of the same size reduction, not adding.

## 4. Alternatives
Do nothing (chosen). Apply taper to x_sprsz05 only: negative. Hard no-avg-down: already REJECTED (039).

## 5. Risks and rollback
None, nothing shipped.

## 6. Independent cross-check
- Not re-executed (rejected, no code). Consistency: champion d +1.3..+2.8 with CI spanning 0 is within noise (worth <$3 on a +28 total); on x_sprsz05 it is significantly negative; 6 variants one split. Needed? marginal. Rejection sound; nothing shipped, existing arms untouched. Regime: single 9-day window.
VERDICT: CLEAR

## 7. Decision
(MANAGER) none needed.

## 8. Post-deployment review
n/a
