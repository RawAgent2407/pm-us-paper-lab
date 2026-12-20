# Favourite entry vs prior-10min momentum (2026-12-20 pass, 27 rec files, new file tiny)
Script: 20261220c-fav-momentum.py. Entry = first live ask/NO-price in 0.70-0.90, net of fee+1c slip, unit = entry (32 games, 38 entries after requiring >=5min history). Split 60/40 by time.
- all: train +0.123 [-.01,.23] n22; test +0.001 [-.18,.17] n16.
- rising >=+1c: train +0.11, test -0.03 (n14). Falling/flat slices n<=3: not reportable.
Verdict: no momentum filter supported; n too small, test ~0. DISCARD (no spec). Re-run of 20261220b on 27 files: numbers identical (no new resolved games); favourite status unchanged PROMISING/UNPROVEN, expectation +0.05..0.10, #1 x_fav70 fresh-games gate (>=60 games, CI90>0).
