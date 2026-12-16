# 20261216 min-spread robustness check, alt. fill model + price buckets (hyp b, c-lite)  VERDICT: min-spread NOT robust -> downgrade
Data: 9 rec files (1 new vs prior note). Independent re-implementation (script not committed; ~40 lines): every print with p<=bid (buy) or p>=ask (sell) against the last book row (age<=120s, also tested <=5s, <=30s, any) is a maker fill at the touch price; markout = side*(mid(t+300..420s) - fill), cents; makers fee-free; units=(file,market), bootstrap 90% over units (300 resamples). Train=files 1-5, test=files 6-9. 'through' = strict trade through our price (conservative fill).
| spread>= | quote age | train units/fills mean c [CI90] | test units/fills mean c [CI90] |
|---|---|---|---|
| .02 | <=120s | 55/1967 +0.33 [-1.8,+2.0] | 55/2061 -1.14 [-3.5,+0.1] |
| .03 | <=120s | 37/906 +0.46 [-2.5,+4.0] | 36/1078 -0.60 [-2.9,+1.0] |
| .02 | any | 66/2025 +0.45 [-1.5,+2.2] | 60/2090 -1.10 [-3.2,+0.04] |
| .02 through | <=120s | 20/721 +0.52 [-2.2,+2.9] | 16/706 -2.30 [-5.7,-1.2] |
Price buckets (mid<.2|>.8 vs .2-.8): extremes are WORSE on test (-3.6..-7.6c, CI wide, 10-33 units); mid bucket ~0 (+0.2..+0.6 at .03, CI spans 0).
Reading: the earlier +2.6c/+4.7c (CI>0) does not reproduce with per-print fills and stale-quote filtering; all CIs include 0, point estimates on test are <=0. The earlier result likely depended on the fill-at-touch/quote-event definition (stale-quote/selection artefact, same family as flow-follow note). Not a proof it is false: different fill models give different answers => effect is within model noise.
Verdict: treat min_spread as UNPROVEN, not 'SURVIVES'. Do not rely on offline markout to select it; paper A/B is the only evidence, and only with >=100 units. Fee at p=.5 for taker flatten ~1.7c exceeds any estimate here.
No new spec. Existing arms-only sweep of `min_spread` {0.02,0.03} may continue as a cheap test but expected edge ~0.
Data request unchanged: aggressor side, sizes, resolution outcomes.
