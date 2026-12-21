# Independent check of fav_dip (analyst 031) - 2026-12-21 00:40 run, 29 rec files (+1 since last pass, no new resolved fav games beyond rerun)
Script 20261221-dip-independent.py. Own outcome inference (final book), live-only, first-passage entry per side, taker fee 0.0695p(1-p) + 1c slip, unit = game, older 60% / newer 40% by game start, bootstrap 90%.
| set | train (games, net/share) | test | all |
|---|---|---|---|
| DIP: side peaked mid>=0.85, then ask in 0.70-0.85 | n23 +0.144, 0 losers | n17 +0.057 CI[-.03,.12], 3 losers | n40 +0.107 [.07,.14] |
| DIP pk0.80, band 0.65-0.78 | n20 +0.211 | n14 -0.006 CI[-.15,.14] | n34 +0.122 |
| CONTROL non-dip: same band 0.70-0.85, side never peaked >=0.85 | n25 +0.162 | n15 +0.064 CI[-.04,.17] | n40 +0.125 [.065,.18] |
Finding: the dip condition adds NOTHING over a plain 0.70-0.85 favourite (+0.107 vs +0.125 all; test +0.057 vs +0.064). The "dip" edge is the generic in-game-favourite edge, which is shrinking on the newest games (0.7-0.9 older +0.155 -> newer +0.093; 0.8-0.9 newer +0.039 CI [-.04,.11]; 0.9-0.95 newer +0.02 CI incl 0). Analyst's 24/25 wins and TEST +15.8 are not reproduced as a distinct effect under my sizing/loser definition (I find 3 losing dip games in test); x_fav_dip is not an independent signal.
Verdict: fav_dip NOT supported as a separate edge; keep as forward arm only (no cost) but do not count it as new evidence, and do not size up. Edge decay in 0.8+ buckets is the main risk: expect x_fav70-band (0.70-0.80) to hold best (newer +0.096 CI [.003,.17]), 0.8-0.9 ~ +0.04 (CI incl 0).
Filter spec (ANALYST, default-off, untested beyond this): none new. Existing evidence favours lowering fav_th toward 0.70 rather than gating by dip.
