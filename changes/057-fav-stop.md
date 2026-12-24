# 057 fav stop-loss (fav_stop)
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-24 09:30 UTC   Touches: none (prototype wraps Engine._fav in changes/057-fav-stop.py)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
x_fav80/85/dip hold to the result; worst single-file TEST run -7.0 (f85), -6.6 (f80), -2.3 (dip). Forward evidence is tiny (x_fav85 +3.4 over 6 fills); replay TEST f85 +8.0, f80 -0.2, dip +20.1 on 38-48 fills. Idea: cut losers early (sell taker when side bid <= entry - X). Source: analyst loss-cutting mandate (WAR ROOM). Evidence is < 100 units, so the bar for shipping is high.

## 2. Change (exactly what)
Prototype only: sell the whole fav position at taker (bid - sw_slip, full fee) once bid <= avg entry - X, X in {0.10,0.15,0.20,0.30}. No bot.py change, no arm. Existing arms untouched (nothing shipped).

## 3. Evidence
43 rec files, per-file replay, 21 train / 22 test by time, 12 stop variants + 3 controls, paired 90% bootstrap, +1 tick adverse penalty on the stop fill (output: changes/057-output.txt).
TEST P&L, no penalty (control -> best stop): f85 +8.04 -> -3.46 (X .30, d -11.5 CI [-31,+7]); f80 -0.19 -> -4.48 (d -4.3 CI spans 0); dip +20.06 -> +7.16 (d -12.9 CI [-28,+0.2]). Every variant has negative dTEST; tight stops (.10) are significantly negative (f85 d -25 [-48,-3]; dip d -34 [-57,-13]). TRAIN also falls (f85 +17.3 -> -6.5 at .10). Worst TEST run improves only marginally (f85 -7.0 -> -3.7 at .30) while total P&L drops more. +1 tick penalty: same sign everywhere.
Reason: in-game favourite prices are noisy and mean-reverting; stopping converts temporary dips into realised loss plus a second taker fee, and forfeits wins that recover.

## 4. Alternatives considered
- Do nothing (chosen): hold-to-result already beats every stop variant.
- Entry-side filters (NFL/hour slices): explorer 20261224c shows no slice survives OOS.
- Exposure caps: order_usd/max_exposure are risk limits, not touched.

## 5. Risks and rollback
Nothing shipped; main untouched.

## 6. Independent cross-check (SKEPTIC)
Pending: re-run changes/057-fav-stop.py (args main_repo databranch_dir).

## 7. Decision (MANAGER, 2026-12-24 09:55 UTC)
REJECT (no code shipped). Problem not needed: stops lower TEST P&L for all 3 fav arms, TRAIN also falls, tight stops significantly negative. Skeptic section 6 still pending; rejection needs no further action, arms stay 13/14.
