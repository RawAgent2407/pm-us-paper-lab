# NO-leg ablations / negatives (pass 34) + loss-cut note for winners
Same prototype. Use as guardrails for the NO-leg spec.
1. Longshot threshold: 0.2 -> +44 (CI [+26,+70]); 0.3 -> +95; 0.5 (NO-leg ON TOP of YES leg) +209 total vs +233 alone = NO leg stacked adds nothing; param-sweep {0.2,0.3} only, do not widen past 0.3 (0.5 NO-leg-only not measured separately; stacked NOleg +48).
2. Champion (skip_live, min_spread .02): NO-only +1.6 (367 fills); stacked -19 total. Do NOT add NO leg to champion/x_champ_notec.
3. Full symmetric two-sided (all prices): x_ao_sz2 +361 but 26k fills vs 15.5k, dust-level sizing artifact suspected; unverified, do not implement.
4. Cutting losses of winners (active_only, x_fav*): no new lever found; the only variance-reducing result is that a stand-alone NO-only arm has worst run -0.4 vs -13.5 for the YES leg, i.e. a diversifier, not a stop. x_fav*: still no fills, nothing testable.
