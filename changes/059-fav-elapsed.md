# 059 fav max-elapsed gate (skip fav entries later than N hours after game start)
Status: REJECTED
Author: analyst   Date: 2026-12-24 15:30 UTC   Touches: none (wrapper in 059-fav-elapsed.py, no bot.py/arms change)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Explorer note (20261220): fav entries >=2h after start net -0.08 (n12, CI incl 0) vs +0.2..0.27 earlier. Fav arms are the only forward-positive family (pooled x_fav85 +13.2, x_fav80 +7.7, dip +6.9) but n<100 fills; loss-cutting idea = skip late entries. Evidence <100 units, so a gate would be post-hoc.

## 2. Change (tested only, NOT implemented)
Wrapper around Engine._fav: skip first entry if now-gameStart > N h, N in {1,2,3}. bot.py and arms untouched (nothing to prove byte-identical).

## 3. Evidence
44 rec files, 22 train / 22 test, same halting engine, fees+slip in. 9 variants, +paired bootstrap 90% (changes/059-output.txt).
- x_fav85 TEST +5.12: el1 +1.34 (d -3.8 [-14.8,+7.1]), el2 +6.29 (d +1.2 [-8.2,+12.6]), el3 +4.17 (d -0.95).
- x_fav80 TEST -4.14: el2 +1.87 (d +6.0 [-4.8,+18.2]), el1 d +3.4; el3 ~0. TRAIN falls (+30.9 -> +21.0 at el2).
- x_fav_dip TEST +16.78: el1 d -16.5 [-29.3,-4.4] (significant loss), el2 d -7.5 [-17.3,+2.9], el3 inert.
- Sign is inconsistent across arms, every CI spans 0 except dip el1 (negative), TRAIN P&L falls everywhere (fills cut 40-75%). Worst-run not improved on f85/dip.

## 4. Alternatives
Do nothing (chosen): gate costs P&L on the best arm. Tighter stop/entry gates already rejected (057/058).

## 5. Risks and rollback
None, no code.

## 6. Independent cross-check (SKEPTIC)
2026-12-24 18:50 UTC. NEEDED: weak, n12 late fills, CI spans 0. ENHANCES: re-ran 059-fav-elapsed.py on 45 files (author 44): all P&L/TRAIN/TEST numbers identical, only bootstrap CI jitter (f85 el1 d -3.78 [-15.0,+7.6]); new file inert; sign inconsistent across arms, TRAIN falls, dip el1 significantly negative; 9 variants one split. SAFE: no code, bot.py/arms untouched. REGIME: one ~10-day window, NFL/NBA heavy. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (Manager 2026-12-24 15:55 UTC): no CI>0, sign inconsistent across arms, TRAIN falls, worst run not improved; Skeptic section 6 still pending, not needed for a rejection.
