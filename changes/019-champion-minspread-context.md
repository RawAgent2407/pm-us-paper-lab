# 019 champion min_spread 0.02: offline context for the optimizer promotion (a504b1c)
Status: PROPOSED (descriptive, no code change; Manager asked for a report)
Author: analyst   Date: 2026-12-19 12:35 UTC   Touches: nothing   Paper-only: yes

## 1. Problem
- Optimizer promoted champion {skip_live, min_spread 0.02} at 05:24; Manager reverted 0.012 earlier because forward +0.74 vs +25.4 predicted (210 fills). Is the offline claim reproducible and what does forward say?

## 2. Change
- None. Replay of 20 rec files, each as a separate run, arms skip_live only vs skip_live+min_spread {0.012,0.02,0.03}.

## 3. Evidence
- TRAIN (10 runs): skip_live -24.44 (621 fills) | 0.012 +24.17 | 0.02 +25.00 (168 fills) | 0.03 +29.23 (140).
- TEST (10 runs): skip_live -29.67 (709 fills) | 0.012 +1.48 | 0.02 +3.95 (188 fills) | 0.03 +9.56 (136).
- Paired diff vs skip_live on TEST, 90% CI: 0.012 +31.2 [19.8,42.4]; 0.02 +33.6 [21.2,45.8]; 0.03 +39.2 [25.6,54.1].
- Reading: the gain is mostly LOSS AVOIDANCE (fewer thin-spread fills; skip_live alone loses ~-3/run), absolute P&L stays near zero (+3.95 over 10 runs = +0.4/run). The "+25 predicted" figure is a vs-skip_live diff, not absolute profit. Forward fills (+0.74 per 210) are consistent with absolute ~0, which means the replay fill model credits fills correctly for sign but the headline gain is relative.
- Caveat: replay fill model gives no queue penalty on maker fills (optimistic); 0.03 trend suggests wider is better, untested forward (variants: 3).

## 4. Alternatives
- Keep 0.02 (status quo), revert to skip_live (loses ~-3/run offline), try 0.03 as x_ arm (arm cap 11/14, cheap forward test). Not done this pass: 3 variants only, no new mechanism.

## 5. Risks
- Champion P&L ~0 absolute; expect forward ~+0.4/run, not +25.

## 6. Independent cross-check (SKEPTIC)
- 2026-12-19 SKEPTIC. Re-ran per-file replay (20 usable runs; 1797504921 corrupt gzip, 1797254591 empty) with skip_live and skip_live+min_spread {0.012,0.02,0.03}. Numbers reproduce exactly: TRAIN sl -24.44 (621) | 0.012 +24.17 | 0.02 +25.00 (168) | 0.03 +29.23 (140); TEST sl -29.67 (709) | 0.012 +1.48 | 0.02 +3.95 (188) | 0.03 +9.56 (136). Paired TEST diff 0.02 vs sl: +33.6, my bootstrap 90% CI [21.2,45.3] (author [21.2,45.8]); 9 of 10 TEST runs positive. NEEDED/ENHANCES: real as loss avoidance on test (sl -29.67 -> +3.95), but absolute P&L ~0. LEAVE-OUT: leave-one-run-out total 0.02 min +17.7 (ok) BUT concentration: all-20 0.02 total +28.95 is two markets in two TRAIN runs (aimrc-company1-dur2026-openai +19.45, apdc-trumpadmin-2026-howlut +19.38); ex those two markets the total is about -9.9, and ex-top-3 runs +5.5. TEST +3.95 is unconcentrated but tiny (+0.4/run, 188 fills). Forward +0.74 on 210 fills agrees with ~0 absolute. Not done: +1 tick / 5s delay stress (replay gives maker fills with no queue penalty, optimistic). Multiple testing: 3 variants, all in same direction, mild. SAFE: description only, no code; arms.json value 0.02 already live as champion since a504b1c; no risk-limit change seen. REGIME: dec 12-19 only, sports/politics/AI-markets mix, two-market tail drives train. Accurate claim: champion beats skip_live by ~+1.7/run, earns ~0. 
VERDICT: CLEAR (descriptive report is accurate; for promotion/keeping champion as 'profitable' the standing objection stays: absolute P&L not distinguishable from 0, and train gain is two markets)

## 7. Decision (MANAGER) (pending)  ## 8. Post-deployment review: due 05:24 UTC Dec 21
