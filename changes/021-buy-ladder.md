# 021 buy ladder (no averaging down) for active_only / base (research/20261219-buy-ladder.md)

Status: REJECTED (no code on main, no arm)
Author: analyst   Date: 2026-12-19 18:30 UTC   Touches: none shipped (scratch wrapper around bot.strategy, not committed)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- active_only/base lose most in markets where the mm rule re-buys lower as price falls (worst markets -9..-11). base: TRAIN -71.5 / TEST -79.8 over 23 rec files (~4000 fills, the biggest sustained leak). active_only TRAIN -45.1 / TEST +126.6 (outlier-game driven, see 018/020).
- Evidence: ~4,000 base fills, ~10,000 active_only fills, ~300 (run,market) units per arm.

## 2. Change (tested, not shipped)
- `ladder_step` (default 0 = off): if held>0 and the new BUY price > last BUY fill price - step, omit the BUY (SELL kept); last price resets when flat. Steps {0.01,0.02,0.04}. Scratch monkeypatch of bot.strategy + fill callback.
- Existing arms identical: step-0 control arms equal the stock replay of the newest file (base -2.4844, active_only -2.2513, exact match); no code reached main.

## 3. Evidence
Fresh Engine per rec file (23 files, last truncated file tolerated), fees+slip by simulator, 50/50 by time (train 11 oldest, test 12 newest). 3 variants x 2 arms = 6 tested, step chosen on train only.
| arm | step | TRAIN pnl (diff) | TEST pnl (diff vs step 0) | TEST diff CI90 (paired file x market) | worst TEST run | TEST fills |
|---|---|---|---|---|---|---|
| base | 0 | -71.5 | -79.8 | | -35.8 | 2012 |
| base | 0.01 | -71.9 (-0.4) | -82.7 (-3.0) | [-8.8,+1.8] | -35.3 | 1845 |
| base | 0.02 | -72.7 (-1.2) | -75.8 (+4.0) | [-5.2,+14.7] | -28.0 | 1794 |
| base | 0.04 | -71.5 (0.0) | -76.1 (+3.7) | [-8.5,+18.4] | -26.9 | 1759 |
| active_only | 0 | -45.1 | +126.6 | | -6.3 | 7106 |
| active_only | 0.01 | -49.3 (-4.2) | +95.1 (-31.6) | [-54.2,-8.9] | -6.3 | 5796 |
| active_only | 0.02 | -24.1 (+21.0) | +76.4 (-50.3) | [-91.3,-15.2] | -4.8 | 5250 |
| active_only | 0.04 | -11.4 (+33.6) | +68.0 (-58.6) | [-101.0,-22.9] | -5.6 | 5142 |
- Train-best step (0.04) helps active_only on train (+33.6, CI [-1.6,+75.4]) but flips sign on TEST (-58.6, CI excludes 0). base: indistinguishable from 0 on both halves.
- Reading: the ladder cuts the winners in live games (they also average down and then revert; same finding as 018). base's loss is not from stacking at falling prices: ladder removes 12% of fills with ~0 P&L change.
- Ship rule (TEST > 0 after fees and worst run no worse): base TEST negative at every step -> fail; active_only TEST positive but paired diff negative with CI < 0 -> fail.
- Robustness (LOMO, +1 tick) not run: rule failed on the primary criterion.

## 4. Alternatives considered
- Do nothing (chosen).
- mkt_stop_usd (018): REJECTED for the same cause (winners dip).
- Smaller max_pos: changes risk limits, not allowed.

## 5. Risks and rollback
- None, nothing shipped.

## 6. Independent cross-check (SKEPTIC)
- NEEDED? base leak is real in sign (replay: base TRAIN -70.89, TEST -62.87 on 22 files; author shows -71.5/-79.8 on 23 incl. truncated file: TEST differs by ~17, unexplained, likely the truncated-file partial run or split boundary; flag, does not change conclusion). Cause is mostly fees (flatten fee 2.73 of -2.48 on newest run), not averaging down.
- ENHANCES? No. Ladder removes ~12% of base fills with ~0 pnl change (CI spans 0), and flips active_only sign train->test (+33.6 -> -58.6, CI excludes 0): textbook in-sample overfit, step picked on train. 6 variants vs one split; none survives. Control step-0 reproduces exactly (base -2.4844, active_only -2.2513).
- SAFE? Nothing shipped, no risk/accounting change; scratch monkeypatch only.
- REGIME: active_only TEST is the 3-game outlier set; the ladder result there is about cutting those winners, not a general finding.
VERDICT: CLEAR (rejection sound)

## 7. Decision (MANAGER)
- REJECT (agree). Active_only train +33.6 -> test -58.6 (CI<0) = overfit, base ~0 effect; Skeptic CLEAR, step-0 controls reproduce exactly (unexplained 17 gap in author's base TEST noted, does not change sign). Paper-only, no risk-limit change. (Manager 2026-12-19 18:55 UTC)
