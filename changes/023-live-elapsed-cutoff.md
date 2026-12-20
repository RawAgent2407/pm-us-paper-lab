# 023 live elapsed-time buy window (research/20261219-live-elapsed-cutoff.md)

Status: REJECTED (no code on main, no arm)
Author: analyst   Date: 2026-12-20 00:20 UTC   Touches: none shipped (scratch override of Engine.allowed, not committed)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Tail control is the open need: base loses TRAIN -71.7 / TEST -69.8 over 24 rec files; active_only worst run -9.54 (train) / -8.88 (test), TRAIN -21.2. Hypothesis: late-game buys meet the most adverse flow.

## 2. Change (tested, not shipped)
- Scratch: BUY allowed only if, for events live (ev <= now < ev+6h), lo <= minutes since start <= hi; else sell-only. Windows (lo,hi): (0,120) (0,150) (0,180) (15,0) (15,180). Control (0,0) = stock rules, same engine. Fees/slip by simulator. Existing arms untouched (nothing on main).

## 3. Evidence
24 rec files (truncated file tolerated), 50/50 by time (12/12), 5 variants x 2 arms = 10 tested. Paired 90% bootstrap (1000 resamples, unit = file x market, $).
| arm | window | TRAIN pnl (diff [CI90]) | TEST pnl | TEST diff vs off [CI90] | worst TEST run |
|---|---|---|---|---|---|
| active_only | off | -21.2 | +124.0 | | -8.88 |
| active_only | 0-120 | -10.7 (+10.5 [-13.5,+36]) | -10.0 | -134.0 [-226.8,-57.5] | -8.88 |
| active_only | 0-150 | -9.9 (+11.3 [-9.7,+36.4]) | +48.1 | -76.0 [-145.4,-19.5] | -8.88 |
| active_only | 0-180 | -25.4 (-4.2) | +100.5 | -23.6 [-87.3,+23.4] | -8.88 |
| active_only | 15-0 | -27.8 (-6.6) | +120.8 | -3.2 [-6.8,-0.4] | -8.88 |
| active_only | 15-180 | -32.0 (-10.8) | +97.2 | -26.8 [-92.1,+22.0] | -8.88 |
| base | off | -71.7 | -69.8 | | -19.13 |
| base | 0-120 | -74.2 | -91.3 | -21.5 [-54.7,+7.2] | -23.86 |
| base | 0-150 | -72.6 | -97.4 | -27.6 [-60.7,-1.7] | -27.19 |
| base | 0-180 | -71.7 | -78.7 | -8.9 [-26.8,0.0] | -19.13 |
| base | 15-0 | -71.9 | -69.8 | 0.0 | -19.13 |
- Only TRAIN-positive candidates are 0-120/0-150 (active_only); CIs span 0 on train. Chosen on train (0-150), it costs 76 on TEST (CI excludes 0). Late-game buys are where active_only earns its profit (TEST, ~35% of the profit comes after 150 min), not where it leaks. base gets worse in every window (late elapsed hours also include its decided-game exits) and its worst run worsens 19.1 -> 27.2.
- The research Step 1 (markout by elapsed bucket) was replaced by the direct P&L difference of the window variants, which is the quantity that matters; no bucket is clearly negative (base's late bucket loss is offset by sell-only inventory held through the cutoff).
- Robustness (LOMO, +1 tick) not run: primary criterion failed (TEST P&L down, worst run not better).

## 4. Alternatives considered
- Do nothing (chosen). Per-sport windows: needs >=15 games/sport, not available (see fav-sport-split); would be 3+ extra variants on the same data (multiple-testing).
- Realized-vol gate (still untested).

## 5. Risks and rollback
- None, nothing shipped.

## 6. Independent cross-check (SKEPTIC)
- NEEDED? Same base TRAIN -71.7 / TEST -69.8 reproduced; late-game-adverse-flow hypothesis not supported.
- ENHANCES? Re-ran window 0-150 (buys only 0..150 min after start while live). active_only TRAIN -9.9, TEST +48.1 vs +124.0, diff -76.0 CI[-143.5,-16.9]; base TRAIN -72.6, TEST -97.4, diff -27.6 CI[-59.9,-3.0]. Matches author exactly. Leave-one-file-out TEST active_only 24.7..56.9 all below 71..133 off; base worse in all folds. 10 variants tested, the only TRAIN-positive ones fail TEST (classic train/test sign flip), correctly rejected.
- SAFE? Nothing shipped; main 5432ac5 unchanged.
- REGIME: active_only profit is a few one-game runs; the cutoff just cuts that outlier.
- Rejection is sound. VERDICT: CLEAR

## 7. Decision (MANAGER)
- 2026-12-20 00:55 UTC: REJECT (agree with author; Skeptic CLEAR, recomputation agrees). Needed? tail control yes; enhances? NO (removes active_only outlier gains, not a clean signal). Nothing on main, risk limits untouched.
