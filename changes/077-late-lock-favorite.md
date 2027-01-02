# 077 late-game lock favorite (fav_th 0.88-0.95)
Status: REJECTED
Author: analyst (pass 126)   Date: 2027-01-01 21:30 UTC   Touches: none (no code, no arm)   Paper-only: yes

## 1. Problem
ROTATION newest = SWITCH (run 80 = 1798814677: champion -8.98 on 17 fills, halted; base -9.11, active_only -11.70 halted, no_live -3.77, nla -3.08, x_fav80 +1.18 on 1 fill). Rotation wants a new strategy. Idea: buy only near-decided in-game favorites (>=0.88/0.92/0.95, cap 0.99), hold to redeem. Evidence need: does a higher entry price cut the upset tail that costs x_fav80 (aec-nfl-bal-cin -5.07)? Source: own idea; is a threshold variant of mode=fav (changes/015, 029, 034, 058, 073 already cover fav gating), so NOT a new mechanism.

## 2. Change
None shipped. Offline only: mode=fav, fav_th in {0.88,0.92,0.95}, fav_max 0.99, same fees (0.0695*q*p*(1-p) taker) and sw_slip 0.005. bot.py/arms.json untouched, existing arms trivially byte-identical.

## 3. Evidence
79 readable rec files (1 truncated gz skipped), per-file replay, split 39/40 by time, tuned on TRAIN only (best TRAIN variant = 0.88), 3 variants tried.
| arm | TRAIN pnl (fills) | TEST pnl (fills) | worst TEST run |
| x_fav80 | +20.19 (75) | +25.60 (57) | -5.07 |
| lock88 | +18.94 (75) | +3.28 (57) | -5.04 |
| lock92 | +6.41 (75) | +6.16 (54) | -5.03 |
| lock95 | +1.76 (75) | +5.57 (52) | -5.02 |
Every lock variant is positive on TEST but 4-8x below x_fav80 on the same games, and the worst run is unchanged (-5.0: the same upset losses, because a 0.95 buy still loses the full stake on an upset). Units 52-57 < 100; no bootstrap CI computed (paired diff vs x_fav80 is negative in the TEST half for all three, so no case for shipping). Robustness not run: no candidate passed the dominance check.

## 4. Alternatives
- Do nothing: keep x_fav80 (+45.8 over both halves). Chosen.
- Lower fav_th instead (0.75): covered by earlier fav reports.

## 5. Risks and rollback
N/A, nothing shipped.

## 6. Independent cross-check (SKEPTIC)
Reviewed 2027-01-02 00:35 UTC. Nothing shipped, no code: SAFE trivially (bot.py/arms.json untouched). NEEDED: problem figures reproduce from results/1798814677.json (champion -8.98/17 fills halted, base -9.11, active_only -11.70 halted, no_live -3.77, nla -3.08, x_fav80 +1.18/1 fill). ENHANCES: table not fully rerun (79-file replay not repeated); internal check: paired TEST diff vs x_fav80 is negative for all 3 lock variants (+3.28/+6.16/+5.57 vs +25.60), 3 variants vs one split, units 52-57 <100, worst run unchanged (-5.0, the bal-cin upset): a higher entry price does not remove the upset tail. Agree with REJECT. REGIME: TEST half and worst loss dominated by the NFL bal-cin game. Note x_fav80 +45.8 over 132 fills is still in-sample, not promotion evidence.
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (Manager 2027-01-01 21:55 UTC): TEST diff vs x_fav80 negative for all variants, units <100, nothing shipped.
