# 037 Pregame favorite hold (favorite-longshot bias, new strategy for ROTATION switch)

Status: REJECTED (INCONCLUSIVE: n<=10 resolved pregame entries; no code, no arm)
Author: analyst   Date: 2026-12-21 18:30 UTC   Touches: nothing on main (offline only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- ROTATION newest entry = SWITCH (run 1797847931, champion -0.22 -> x_fav90). Rule: invent one NEW mechanism. Candidate: buy the favorite side (YES or NO) BEFORE the game starts at 0.80-0.95 and hold to resolution (favorite-longshot bias; no in-game dependence, different from x_fav* which needs a started game).
- Evidence base: 481 market series in 32 rec files (one truncated, 1797504921, read up to EOF); 184 markets resolved inside the data window (bid>=0.98 or ask<=0.02 at last book); only 79 of them have a pregame observation. Resolution is outcome-driven, not price-selected, so no selection of winners.
- Loss to explain: none (new strategy); mm/fav arms unchanged.

## 2. Change (exactly what)
- Would be mode "pfav" (default off): one taker entry per market while now < gameStartTime, side price (ask+0.005 / 1-bid+0.005) in [lo,hi], spread <= 0.06, fee 0.0695*p*(1-p), redeem at 1/0. Not implemented. Main untouched (existing arms trivially byte-identical).

## 3. Evidence it helps
- Harness changes/037-pregame-fav.py (reads series from 037-scan.py), output changes/037-output.txt. 5 price bands x 4 pregame windows x 3 category sets = 60 variants, $5/entry, 50/50 split by entry time (no tuning; all reported).
- Result: resolved pregame entries per variant are 0-10. Typical (all cats, any pregame time, 0.80-0.90): n=5, +4.1 USD, 100% win, TRAIN +1.9 (n2) / TEST +2.2 (n3). 0.85-0.95: n=5 +3.4. Extreme band 0.92-0.98: n=4, -4.7 (one 0.98 loss costs 5 USD). Wider 0.70-0.85: n=10, -4.0, TEST -5.4 (n5, 60% win). Category "other": n<=2.
- A 100% win rate on n=5 is consistent with fair pricing (breakeven win rate at p=0.85 incl. fee is ~87%); one loss at 0.85 removes ~4 wins. No paired CI is meaningful at this n; leave-one-market-out would flip the sign on the 0.92+ band. Not enough data to confirm OR reject the favorite-longshot bias.

## 4. Alternatives considered
- Do nothing / keep x_fav90 as active (chosen): the in-game x_fav family already covers favorites with n~25-50 games.
- Run pfav forward as an arm: rejected for now; cap-14 arms are free (11/14) but the data cannot say anything, and a forward arm would also trade ~1 market/day. Re-open when rec has >=40 resolved pregame favorites (est. +3 weeks of recording), or if the Data Engineer records longer pre-game windows for aec- markets (most games resolve after the 335-min run ends, which is why n is tiny).

## 5. Risks and rollback
- None (no code shipped).

## 6. Independent cross-check (SKEPTIC)
2026-12-21 18:45 UTC: not re-run (ships nothing); from 037-output.txt. 1) NEEDED: no problem to fix; new idea. 2) Evidence is n=0-10 per variant of 60 tried (multiple testing): best all/1000/0.80-0.90 n=5 +4.10 (100% win, break-even ~87%, p(5/5 | fair) ~ 0.5), 0.92-0.98 n=4 -4.66, 0.70-0.85 n=10 -3.98 TEST -5.44; no CI meaningful, LOMO flips sign. Author correctly calls it INCONCLUSIVE. 3) SAFE: no code. 4) REGIME: 79 pregame markets, one ~2-week window, mostly sports weekend. Rejection/defer sound; re-open at >=40 resolved pregame favorites. VERDICT: CLEAR

## 7. Decision (MANAGER)
- 2026-12-21 18:55 UTC REJECT (defer): no code shipped, evidence n<=10 per variant of 60, cannot confirm or reject the bias; Skeptic CLEAR. Re-open at >=40 resolved pregame favourites. Paper-only, no risk limits touched.

## 8. Post-deployment review
- n/a
