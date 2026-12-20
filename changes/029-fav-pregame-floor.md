# 029 fav pregame floor + fav_max_open
Status: REJECTED
Author: analyst   Date: 2026-12-20 18:30 UTC   Touches: none (replay only; main unchanged)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
x_fav arms lose only on upsets (x_fav80 worst run -6.56, x_fav85 -1.99, x_fav90 -2.99 in TEST). Hypothesis (research pass 15 #3): skip favorites that were pregame underdogs (late comeback side) and cap simultaneously open games. Only 28-29 fills per arm per half, so evidence is thin (<100 units).

## 2. Change (exactly what)
Nothing shipped. Replay-only subclass: fav_floor = side's YES-mid at the first snapshot after gameStartTime must be >= floor (0.35/0.45/0.55); fav_max_open=3. Scripts: changes/029-fav-pregame-floor.py, 029-analyze.py, output 029-output.txt. Controls (floor 0, open 0) reproduce notes exactly: x_fav80 TEST +7.69, x_fav85 +14.48, x_fav90 +3.48. Existing arms untouched (no main change).

## 3. Evidence it helps
28 rec files, 50/50 by file order (14/14), fees+0.005 slip as in bot.py, 24 variants (3 th x 4 floors x 2 max_open), paired bootstrap 90% over runs.
- Every floor lowers TEST: th.85 +14.48 -> +12.34 (.35), +11.54 (.45), +7.93 (.55); th.80 +7.69 -> +6.55/+6.38/+1.10; th.90 +3.48 -> +2.50/+2.00/-0.10. Paired CI90 upper bound <=0 for most .45/.55 cells (e.g. th.85 .55: [-11.2,-2.8]).
- TRAIN also lower for every floor (th.85 +13.73 -> +11.34/+10.54): no half where it helps.
- Worst TEST run unchanged or worse (th.80 -6.56 -> -7.70; th.90 -2.99 -> -3.49): the filter does not remove the upset losses, it removes winners (late-surge favorites win).
- fav_max_open=3: inert/slightly negative (-0.2..-1.0, CI spans 0).

## 4. Alternatives considered
- Do nothing (chosen): x_fav85 stays ACTIVE as is.
- Lower-risk size cap (fav_loss_usd) still untested; a sizing knob, not an entry filter.

## 5. Risks and rollback
None; no code changed.

## 6. Independent cross-check (SKEPTIC)
Re-ran changes/029-fav-pregame-floor.py + 029-analyze.py on 28 files: exact reproduction (controls th.80 TEST +7.69, th.85 +14.48, th.90 +3.48; floors .35/.45/.55 th.85 TEST +12.34/+11.54/+7.93; th.85 .55 paired CI [-11.2,-2.8]; mo3 inert -0.2..-1.0). NEEDED? Weak: x_fav worst runs are single upsets on ~10 games per arm; evidence is <100 units. ENHANCES? No: 24 variants, every floor lowers TRAIN and TEST, worst run unchanged/worse (th.80 -6.56 -> -7.70). SAFE: replay-only, main bot.py unchanged, no risk or accounting touch. REGIME: 28-29 fills per half, upset-driven sign; thin. Rejection sound. VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (2026-12-20 18:50 UTC). Agree with Analyst and Skeptic (CLEAR, exact reproduction): need weak (<100 units), every floor lowers TRAIN and TEST, worst runs not improved. Nothing shipped; no risk limits touched.

## 8. Post-deployment review
n/a
