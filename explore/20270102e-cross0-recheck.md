# 2027-01-02 16:40 run: cross0 (fav_max_lead_changes=0) recheck on current data
Script 20270102e-cross0-recheck.py (reuses 20270102d setup: aec, in-game first-passage entry 0.70-0.90, +1c slip, fee 0.0695p(1-p), train older 60% / test newer 40%, 90% bootstrap).
- 141 entries, cross0 n82 (1 entry per game, so game-clustered = plain bootstrap). All: +0.095 [.032,.153]. Train n52 +0.074 [-.013,.154] (CI now includes 0; was [.012,.164] last run). Test n30 +0.132 [.055,.196].
- cross>=1 complement n59: -0.004 [-.10,.08] -> no edge; the split is the useful part.
- By sport cross0: nba train +.093/test +.118 (both CI incl 0); nfl train -.162 n10 / test +.197 n9 (sign flips, unreliable); cfb +.191 n7 / +.085 n8 (tiny). No sport-level claim.
Verdict: cross0 stays PROMISING/UNPROVEN. Pooled CI>0 and test CI>0, but train CI touches 0 and n is ~82 games across 3 sports with a flat middle third. No new spec; 20270102d spec (fav_max_lead_changes=0, default off, kill if fresh n>=30 mean <= +0.02) stands. No new rec data since last run.
