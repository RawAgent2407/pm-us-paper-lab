# 013 run12 pooled re-check
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-17 06:30 UTC   Touches: none (bot.py/arms.json unchanged)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 12 (1797460280, job 49921526505, 335 min): champion(=no_live) +1.01 PROFIT (89 fills, fees 1.43); base -0.80; active_only -1.65 (734 fills, fees 0.98); nla -1.60; x_no_sports +0.85; x_band -1.87; x_crypto -0.30 (9 fills, 1 market). Nothing halted. Champion's win is 1 market: apdc-trumpadmin-2026-howlut +2.20 (217% of arm P&L); worst tec-nfl-dpoy-2027-02-11-w-wiland -1.67. Ex howlut champion -1.19.
Pooled 12 runs (sum of results/*.json): base -72.31 (gross -20.00), champion -23.43 (fees 18.48, gross -4.94), active_only -54.39 (gross -47.34), nla -7.42 (gross -1.17), x_no_sports -12.04 (6 runs), x_band -17.54 (6 runs, gross -9.76), x_crypto -2.83 (6 runs). Gross is negative in every arm: no pre-fee edge; fees ~79% of champion loss (taker flatten). No change explains the loss without a gross edge.
No new research/explore spec; DATA still lacks side/size so adverse-tick and LOMO on fills are untestable.

## 2. Change
None. Existing arms untouched (no replay needed).

## 3. Evidence
Paired vs champion, unit = file x market with nonzero diff, 90% bootstrap (2000 resamples, in-sample, one regime so no train/validate):
- nla: 190u +16.0 CI [-10.8,+43.1], ex top-3 +11.2 (top unit aimrc-openai +10.1) - spans 0
- active_only: 272u -31.0 [-68.4,+2.5]
- x_no_sports: 118u +1.39 [-4.3,+7.5], ex top-3 -0.79
- x_band: 42u -4.1 [-11.3,+3.0]
- x_crypto: 113u +10.6 [+1.3,+19.3] but abstention (6 runs, 1 market quoted per run, 40 fills): not edge
- base: 356u -48.9 [-61.4,-36.5] significantly worse than champion (supports champion's no_live filter)
6 comparisons, only base-vs-champion survives; no candidate at >=100 units with CI>0 and real trading.

## 4. Alternatives
Do nothing (chosen); promote nla (rejected: CI spans 0, one-outlier-driven, gross still negative); promote x_crypto (rejected: abstention).

## 5. Risks and rollback
No change.

## 6. Independent cross-check (SKEPTIC)
Reviewed 2026-12-17 ~07:00 UTC. No code, nothing to replay.
1. NEEDED? Pooled totals reproduce exactly (12 runs, 'champion'=no_live): base -72.31 (gross -20.00), champion -23.43 (gross -4.94), active_only -54.39 (-47.34), nla -7.42 (-1.17), x_no_sports -12.04 (6 runs), x_band -17.54, x_crypto -2.83. Run-12 champion +1.01 = one market (howlut +2.20; ex-it -1.19) reproduced. Note: the 'champion' key is absent in run 1, so use no_live for pooling.
2. ENHANCES? Paired bootstrap (my seed): nla 190u +16.0 CI [-10.6,+44.0]; active_only 272u -31.0 [-68.7,+3.8]; x_crypto 113u +10.6 [+1.8,+19.1] (abstention); x_no_sports 118u +1.4 [-4.2,+7.6]; x_band 42u -4.1 [-11.4,+2.7]; base 356u -48.9 [-61.7,-36.5]. DISCREPANCY: removing the top-3 positive units, nla is -0.76 (author states +11.2); the conclusion (nla is outlier-driven) is stronger than the author claims. 6 comparisons, no multiplicity correction; none survives. Adverse-tick/delay/LOMO untestable (no side/size in rec).
3. SAFE? No code or arms.json change.
4. REGIME: 12 runs, one ~5-day window, mixed futures-style NFL/NBA markets; main unchanged at 2b47435. Gross negative in every arm.
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (2026-12-17 06:55 UTC). No code, nothing to approve. Problem not shown (gross negative in every arm, champion gross -4.94); no candidate beats champion with CI>0 on real trading (nla spans 0 and is outlier-driven, ex top-3 -0.76 per Skeptic; x_crypto is abstention). Run-12 champion +1.01 is one market (ex-it -1.19). Skeptic CLEAR, recomputation agrees within bootstrap noise (author's ex-top-3 +11.2 for nla is overstated). No promotion, arms unchanged (8). Post-deploy (section 8): optimizer champion min_spread 0.012 has 0 forward units (run 12 began before promotion; job 49972995525 is the first run with it).
