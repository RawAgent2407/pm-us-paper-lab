# 022 live-only price band on buys (research/20261219-live-price-band.md)

Status: REJECTED (no code on main, no arm)
Author: analyst   Date: 2026-12-19 21:30 UTC   Touches: none shipped (scratch override of Engine.allowed, not committed)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Question: do live-game buys at price extremes (decided/near-decided games) drive the tail losses of base/active_only? base loses TRAIN -71.7 / TEST -69.8 over 24 rec files (~3300 TEST fills); active_only worst TEST run -8.88. Tail control is the open need.

## 2. Change (tested, not shipped)
- Scratch: BUY allowed only if event live (ev <= now < ev+6h) AND lo <= bid <= hi; otherwise sell-only. Bands (0.25,0.75), (0.30,0.70), (0.20,0.80). Control band=None identical to stock rules (same engine, same per-file fresh Engine; fees and slip by simulator).
- Existing arms untouched: nothing reached main.

## 3. Evidence
24 rec files (truncated file tolerated), 50/50 by time (12/12), 3 variants x 2 arms = 6 tested. Paired 90% bootstrap (1000 resamples, unit = file x market, $).
| arm | band | TRAIN pnl (diff, CI90) | TEST pnl | TEST diff vs off [CI90] | worst TEST run |
|---|---|---|---|---|---|
| base | off | -71.7 | -69.8 | | -19.13 |
| base | .25-.75 | -74.8 (-3.1 [-7.7,-0.2]) | -79.6 | -9.9 [-45.7,+24.7] | -12.16 |
| base | .30-.70 | -75.4 (-3.7 [-9.1,+0.7]) | -70.1 | -0.4 [-34.5,+35.0] | -12.06 |
| base | .20-.80 | -72.1 (-0.5 [-1.4,0.0]) | -77.7 | -7.9 [-33.1,+18.3] | -20.81 |
| active_only | off | -21.2 | +124.0 | | -8.88 |
| active_only | .25-.75 | -19.5 (+1.7 [-17,+21]) | +28.2 | -95.8 [-157.5,-41.1] | -8.88 |
| active_only | .30-.70 | -24.7 (-3.5) | +25.2 | -98.9 [-165.4,-43.6] | -8.88 |
| active_only | .20-.80 | -30.1 (-8.9) | +39.6 | -84.5 [-157.9,-30.9] | -8.88 |
- active_only: band removes ~25-35% of fills and ~80% of TEST P&L (CI excludes 0); the outlier live games that make active_only profitable trade at the extremes. Worst run unchanged. base: no benefit on TRAIN (worse, CI<=0 for .25-.75), TEST CI spans 0 and absolute still ~-70..-80. Worst base run improves 19.1 -> 12.1 but only with a TEST total that is worse/equal; fails the ship rule (TEST P&L of base negative; active_only paired diff negative).
- Robustness (LOMO, +1 tick) not run: failed primary criterion.

## 4. Alternatives considered
- Do nothing (chosen).
- Global min_bid/max_bid (favourite-band, earlier rejection x_band -45.8 pooled): same finding.
- live_stop_min (spec 3) / realized-vol gate: still untested.

## 5. Risks and rollback
- None, nothing shipped.

## 6. Independent cross-check (SKEPTIC)
- NEEDED? Problem real only for base (TRAIN -71.7 / TEST -69.8, recomputed exact); tail control for active_only is not a problem the band fixes. 
- ENHANCES? Re-ran (scratch Engine.allowed override, 24 files, 12/12, per-file fresh Engine, paired boot). Band .25-.75: base TRAIN -74.8, TEST -79.6, diff -9.9 CI[-48.0,+22.9]; active_only TRAIN -19.5, TEST +28.2 vs +124.0, diff -95.8 CI[-161.8,-38.8]. Matches author (CI differences only bootstrap seed). Leave-one-file-out on TEST: active_only band stays far below off in every fold (-7.9..37 vs 71..133). 6 variants tested; none beats control on TRAIN with CI>0, so no overfit winner is being shipped. LOMO/+1-tick skipped (primary criterion failed; not needed to confirm rejection).
- SAFE? Nothing shipped; main head 5432ac5 unchanged, no bot.py/arms.json diff. 
- REGIME: active_only TEST +124 is dominated by a few one-game runs (see 018/020), so the band's -96 is mostly removing that outlier, not a clean signal.
- Rejection is sound. VERDICT: CLEAR

## 7. Decision (MANAGER)
- 2026-12-19 21:55 UTC: REJECT (agree with author). Needed? tail control yes; enhances? NO: active_only TEST +124.0 -> +25..+40 (paired CI excludes 0 on the wrong side), worst run unchanged. No code on main, risk limits untouched. Skeptic section 6 still pending; rejection stands regardless (nothing ships).
