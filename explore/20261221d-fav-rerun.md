# Fav in-game rerun, 31 rec files (2026-12-21 12:40 run)
Re-ran 20261221b-fav-slices.py unchanged (only +1 small partial rec file, no new resolved games vs 04:40 run). Same method: first-passage ask in [0.70,0.90), +1c slip + fee 0.0695p(1-p), final-book outcomes, 90% bootstrap, train=older 60% of games.
- Games by start third: 0.112 (n18, win .86) / 0.116 (n18, win .90) / **-0.038 (n19, win .70 vs mean entry price .73)**. Newest third still no edge.
- Test slices: all <=0 or CI incl 0 (0.70-0.75 -0.021 n24; NFL -0.073 n15; NBA +0.004 n8; hour 0-12 -0.049, 12-24 +0.007). No slice filter survives; nothing to implement.
- NHL/ATP test positive (+0.20/+0.28) but n=2 each: noise, not a spec.
Verdict: no new family; x_fav* edge unproven and decaying. Do not promote/size. Base case: expected ~0 until >=60 fresh post-12-19 games. Analyst already rejected fav_max_elapsed_h (034), slip/liquidity (035): consistent.
