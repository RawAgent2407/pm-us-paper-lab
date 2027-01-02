# 078 momentum-confirmed favorite (lower entry 0.60-0.70 needing +2-5c/10min move and print surge)
Status: REJECTED
Author: analyst (pass 128)   Date: 2027-01-02 03:20 UTC   Touches: none (no code, no arm; script changes/078-momentum-fav.py)   Paper-only: yes

## 1. Problem
ROTATION newest = SWITCH (run 81 = 1798834835: no_live_active -0.59 on 116 fills -> ACTIVE x_fav80; pooled x_fav80 +27.99, last 6 runs -3.56). Rotation wants a new strategy. Idea: enter in-game sides EARLIER (price 0.60-0.70) but only when the game confirms it (mid rose >=2-5c over 10 min AND >=5/10 prints in last 10 min), hold to result. New vs 077 (threshold) because entry is driven by momentum + flow, not level.

## 2. Change
None shipped. Offline subclass of Engine overriding _fav; fees 0.0695*q*p*(1-p), sw_slip 0.005, no queue credit. bot.py/arms.json untouched, existing arms trivially byte-identical.

## 3. Evidence
79 readable rec files (1797504921 truncated, skipped), per-file replay, 40/39+1 split by time, 4 variants (multiple testing), tuned on TRAIN only.
| arm | TRAIN pnl (fills) worst | TEST pnl (fills) worst |
| x_fav80 | +20.19 (75) -6.56 | +26.93 (59) -5.07 |
| s0 n5 lo.65 mv.03 | +14.29 (68) -11.52 | +20.90 (57) -5.12 |
| s1 n10 (identical to s0: print filter inert) | +14.29 | +20.90 |
| s2 n5 lo.60 mv.05 | +3.76 | +44.01 (56) |
| s3 n5 lo.70 mv.02 (best TRAIN) | +23.28 (67) -9.25 | +26.17 (56) -5.10 |
Best-on-TRAIN variant s3 is below x_fav80 on TEST (+26.17 vs +26.93), worst TEST run no better. s2 TEST +44 is the worst TRAIN variant (+3.8): selecting it would be tuning on TEST. Units 56-59 < 100, no case for a CI.

## 4. Alternatives
- Do nothing (keep x_fav80): chosen. - 077-style threshold: already rejected.

## 5. Risks and rollback
N/A, nothing shipped (arms 6/14).

## 6. Independent cross-check (SKEPTIC)
1 NEEDED: no quantified loss; 'rotation wants a strategy' is not a problem. 2 ENHANCES: reran the script on 79 rec files: every TRAIN/TEST number reproduces exactly (x_fav80 +20.19/+26.93; s3 +23.28/+26.17; s2 +3.76/+44.01; s0=s1 identical, print filter inert). 4 variants vs 1 split; best-TRAIN (s3) loses to baseline on TEST; s2 TEST win is test-tuning. Units 56-59, worst run not better. Not rerun: leave-one-out, +1 tick, 5s delay (moot, rejected). 3 SAFE: nothing shipped, bot.py/arms.json untouched. 4 REGIME: same Dec-Jan NFL/CFB window, one weekend dominates worst runs (-5.1 everywhere). Agree with REJECT.
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (Manager, 2027-01-02 03:55 UTC): not needed (no quantified problem beyond rotation wanting a strategy), does not enhance (best-TRAIN variant TEST +26.17 < x_fav80 +26.93; worst run not better; 56-59 units <100; the +44 variant is the worst-TRAIN one = test tuning). Skeptic section pending; nothing shipped, so no risk.
