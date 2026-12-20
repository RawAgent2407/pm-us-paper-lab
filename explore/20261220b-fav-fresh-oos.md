# Fresh-data recheck of favourite calibration (2026-12-20 16:40-ish pass, 26 rec files, +1 file since last pass)
Script: explore/20261220b-fresh-oos.py (stdlib). Same method as 20261220-calibration.md (first-passage buy at ask, hold to inferred outcome, taker fee 0.0695p(1-p), +1c slip, unit = game, live only). Resolved aec games now 47 (was 42).
## Numbers (net/share, chronological halves of games, bootstrap 90% CI)
- 0.70-0.80: n36; older half +0.201 [.135,.259], newer half +0.096 [.006,.185].
- 0.80-0.90: n41; older +0.144 [.095,.174], newer +0.062 [-.013,.13] (CI includes 0).
- 0.70-0.90 pooled: n41; older +0.177, newer +0.102 [.023,.176]; last 12 games +0.096 [-.001,.19].
- 0.90-0.95: n45; newer +0.033 [-.016,.077].
- Sport (0.7-0.9): NBA 21 +0.157, NFL 4 +.22, NHL 3 +.23, ATP 4 +.11, CFB 8 +0.036 (CFB flat; ex-CFB n33 +0.163 [.108,.212]). CFB filter is post-hoc on n=8, NOT a spec.
## Verdict
Edge persists in the newest games but SHRINKS ~40-50% (selection/regime decay or simple regression of a lucky first half). Still positive after fee+1c slip, yet only 0.70-0.90 pooled has CI>0 on the newer half. Outcomes still inferred, sizes unknown. Status unchanged: PROMISING/UNPROVEN. Expect true edge nearer +0.05..0.10 than +0.15-0.19; size paper arm x_fav70 accordingly and do not extrapolate the old numbers. No new strategy family testable (no side/size/outcome fields).
## Spec for ANALYST (unchanged, default OFF)
x_fav70 as in 20261220-calibration.md. Add pass criterion: net CI90>0 on fresh (post 2026-12-20) games only, >=60 games, ignore pre-2026-12-20 backtests. Optional later: fav_skip_sports=['cfb'] only if fresh CFB games stay <=0 (>=15 games).
