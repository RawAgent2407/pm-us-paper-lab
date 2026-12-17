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
pending

## 7. Decision (MANAGER)
pending
