# 014 run13 pooled re-check
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-17 12:30 UTC   Touches: none (bot.py/arms.json unchanged)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Run 13 (1797480401): base +1.10, no_live -0.81, active_only +38.66 (2118 fills; one NBA game aec-nba-lal-min-2026-12-16 +39.41, 102% of arm P&L, ex-it -0.75), nla -2.88, champion(min_spread, 11 fills, halted) +1.36, x_no_sports +0.39, x_crypto -0.02 (2 fills), x_band -0.89 (halted).
Pooled 13 runs (sum results/*.json, 'champion'=no_live): base -71.21 (gross -16.13), no_live -24.24 (gross -4.79), active_only -15.73 (gross -8.00), nla -10.30 (gross -3.27), x_no_sports -11.66 (7 runs, gross -0.31), x_band -18.42 (gross -9.45), x_crypto -2.86 (gross -2.12). Gross negative in every arm: no pre-fee edge. No change is needed that evidence supports.
ROTATION.json: newest entry is START x_fav80 (no SWITCH), so normal pass. x_fav80 has no P&L yet in history (pnl null).

## 2. Change
None. Existing arms untouched.

## 3. Evidence
Paired vs no_live, unit = run x market with nonzero diff, 90% bootstrap (2000, in-sample, single regime, no train/validate possible):
- active_only 293u +8.5 [-55.7,+87.7], ex top-3 -38.9 (one-game outlier)
- nla 203u +13.9 [-11.6,+40.8], ex top-3 -2.8
- x_no_sports 134u +2.6 [-3.8,+9.5], ex top-3 -1.6
- x_band 47u -4.2 [-11.6,+3.1]
- x_crypto 128u +11.4 [+2.0,+20.2] but abstention (2 fills this run)
- base 385u -47.0 [-60.9,-32.1] significantly worse than no_live
No candidate has CI>0 on real trading. 6 comparisons, no multiplicity correction. Adverse-tick/LOMO untestable (no side/size in rec).

## 4. Alternatives
Do nothing (chosen); promote active_only (rejected: outlier, ex-top-3 -38.9); promote nla/x_crypto (rejected: CI spans 0 / abstention).

## 5. Risks and rollback
No change.
