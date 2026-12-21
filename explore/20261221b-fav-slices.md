# Fav in-game 0.70-0.90 slice drill + decay check (2026-12-21 04:40 run, 30 rec files)
Script 20261221b-fav-slices.py. Outcomes inferred from final book (61/62 aec games resolved), live only (t>=start), first-passage entry per side at ask in [0.70,0.90), +1c slip + taker fee 0.0695p(1-p), unit = entry (<=2 per game, a game's two sides can both enter -> not fully independent), 90% bootstrap. Train = older 60% of games, test = newer 40%.
| slice | train | test |
|---|---|---|
| all | n36 +0.129 [.03,.21] | n31 -0.040 [-.18,.09] |
| by game-start thirds | +0.112 (n21) / +0.116 (n20) [.00,.22] | newest third -0.049 (n26) [-.20,.10], win rate 0.69 vs 0.86-0.90 |
| price .70-.75 | +0.131 n29 | -0.049 n25 |
| elapsed <1h | +0.25 n15 | -0.09 n15 |
| elapsed 2-3h / >=3h | +0.03 / -0.41 | -0.02 / -0.73 (n1) |
| NBA / NFL / CFB | +0.15 / n2 / +0.07 | -0.03 / -0.07 (n15) / -0.17 |
| spread <1.5c / 1.5-3c / >3c | +.14/+.15/+.04 | -.02/-.03/-.14 |
Findings: (1) the in-game favourite edge is NOT visible on the newest third of games (realised win rate 0.69 vs entry price ~0.73 => no edge; fee+slip then costs ~4c). Older two-thirds were +0.11 each. This is stronger decay than the 20261220b/20261221 reports (which used 41 games). Every sport/price/elapsed/spread slice is <=0 in test, so no slice filter can rescue it - filtering on test slices would be fitting noise (n tiny). (2) Late entries (>=2h elapsed) are the only consistently weak slice in train too (+0.03, -0.41), supporting the optional fav_max_elapsed_h=2 cap, but it does not fix test. (3) Caveats: 18 games per third, cluster-correlated (same night/sport), final-book outcome inference.
Verdict: x_fav* edge is UNPROVEN and currently NOT confirmed; paper P&L of x_fav70 expected ~0 until >=60 fresh games after 12-19 say otherwise. Do NOT promote or size up x_fav arms. No new filter survives.
Spec for ANALYST (default-off, low priority): fav_max_elapsed_h = 2.0 (skip entries when now-start > 2h); judge only on games starting after 2026-12-19. Honest-no-edge is the base case.
