# Per-sport fav_th (x_fav* loss cut)
Priority 3. Status: UNMEASURED (no prototype this pass; x_fav arms had no trades in runs 36-37, so power is tiny).
## Idea
Comeback rates at a given price differ by sport (high-scoring continuous sports e.g. basketball revert more than low-scoring ones at the same win-prob? direction uncertain, I did not verify a number). x_fav* uses one fav_th (0.80/0.85) for all sports; losing entries cost ~0.8-0.85 per share vs +0.15 gain.
## Sources
In-game win-probability / comeback literature (Williams College NBA comeback paper, Gill late-game reversals; snippets only, earlier passes 11/15); Whelan Betfair late-game longshot overpricing (snippet). Nothing for Polymarket US. Unverified.
## Spec
Param fav_th_sport = {} (off). Sport token = slug.split('-')[1] (aec-nba-..., aec-nfl-..., aec-atp-...). Effective fav_th = fav_th_sport.get(sport, fav_th). Step 0 (no code): table of all first in-game fav entries in rec/ by sport token: n, win rate, mean payoff at fav_th; propose a higher threshold only for sports whose win rate < price paid (calibration deficit) with n >= 8; otherwise REJECT. Judge by worst game and ex-top-1, not total.
## Risks
n per sport is tiny (dozens of games total); high snooping. Likely REJECT for lack of power; cheap to check.
