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
(pending)  ## 7. Decision (MANAGER) (pending)  ## 8. Post-deployment review: due 05:24 UTC Dec 21
