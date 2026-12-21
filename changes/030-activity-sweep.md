# 030 activity-gate sweep (min_recent_trades x window_min) on active_only
Status: REJECTED (INCONCLUSIVE on the gain; fails the worst-run rule)
Author: analyst   Date: 2026-12-20 21:30 UTC   Touches: none (arms-only replay; main unchanged, arms 9)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- active_only (min_recent_trades=3, window_min=30) is the money-maker but was never swept. Over 28 rec files it made TRAIN +17.4 / TEST +172.6 (14/14 files, time order); base lost -70.6 / -95.2. Worst TEST run -8.9. Research queue listed "activity-threshold sweep" as untested.
- Evidence: 14 test files, ~8.3k test fills. Source: research/INDEX.md queue.

## 2. Change (exactly what)
- No code. Replay only: min_recent_trades {1,2,3,5,8} x window_min {10,30,60,120} = 20 variants incl. control. Existing arms untouched (nothing edited in main), control ao_3_30 reproduces notes (+17.4/+172.6, same as 028/029 numbers).

## 3. Evidence
- Script changes/030-activity-sweep.py, output changes/030-output.txt. Split: first 14 files TRAIN, last 14 TEST. Fees (0.0695*q*p*(1-p)), sw_slip, no queue credit are the bot's own model. 19 variants tried (multiple testing: expect a few TEST "winners" by chance).
- TRAIN-best (the only legitimate pick): ao_3_10: TRAIN +25.1 (vs +17.4, +7.7), TEST +229.1 vs +172.6, paired TEST +56.5 CI90 [2.8,152.8] (file-level bootstrap, n=14 files), worst TEST run -9.2 vs -8.9 (WORSE), fills 10.8k vs 8.3k.
- Higher TEST variants (ao_5_10 +265.2, ao_8_30 +249.2) are TRAIN-weak (+3.6 / +14.5) so picking them is selecting on TEST. ao_2_x and ao_1_30/60/120 are worse than control on TEST. The pattern is not monotone in n or window (2_10 TEST+240 but TRAIN +5.0; 2_30 TRAIN +0.5), i.e. noise-like. Longer windows are worse (3_60 -7.6, 3_120 -11.2).
- Robustness (leave-one-market-out, +1 tick) NOT run: gain vs control rests on a few files and the train gain is small, so not worth it before the headline gate fails.

## 4. Alternatives
- Do nothing: keep ao_3_30 (chosen). Ship ao_3_10 as x_ arm: rejected because worst TEST run is not better (-9.2 vs -8.9), TRAIN gain only +7.7 on 19 variants, and the CI lower edge 2.8 is within multiple-testing noise. Ship ao_5_10/8_30: would be tuning on TEST.

## 5. Risks and rollback
- None (no change). If a MANAGER wants a forward test of ao_3_10 it is an arms.json-only addition (cap 9/14); revert = delete the arm.

## 6. SKEPTIC
- Not re-run (change is a rejection, ships nothing, main untouched). Sanity from 030-output.txt: ao_3_10 TRAIN +25.1 vs +17.4 (diff +7.7), worst TEST -9.2 vs -8.9; 20 variants tried, TEST winners (5_10, 8_30) are TRAIN-weak = selection on TEST; TRAIN-best has no worst-run improvement. Problem not shown (ao already best arm; the +172 TEST is itself outlier-driven per 018/020). Rejection sound.
VERDICT: CLEAR
## 7. Decision (MANAGER)
- REJECT (2026-12-20 21:55 UTC). Agree with Analyst: (a) problem not shown (active_only already the best arm, no quantified leak); (b) enhancement not proven: only the TRAIN-best ao_3_10 is legitimate, TRAIN gain +7.7 over 19 variants (multiple testing), worst TEST run -9.2 vs -8.9 (worse); other TEST winners are TRAIN-weak = tuning on TEST; (c) Skeptic section 6 still open, so no approval possible anyway; (d) no risk-limit touch, none shipped. No arm added (arms stay 9).
## 8. Post-deployment review
- n/a
