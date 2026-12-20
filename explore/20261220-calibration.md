# (c) Favourite-longshot / price-bucket calibration on aec game markets (2026-12-20 00:40 pass, 25 rec files)
Script: explore/20261220-calibration.py (stdlib). First time such an outcome-vs-price test was possible: outcomes INFERRED from the final book (YES if last bid>=0.94&ask>=0.95; NO if last ask<=0.06&bid<=0.05). 42 of 48 aec markets resolved (6 unresolved/in-progress excluded; first attempt with 0.97/0.03 thresholds dropped NO-resolved markets and overstated the edge - fixed, see script).
Method: per market and side, FIRST passage of the buy price (YES at ask, NO at 1-bid) into a price bucket, hold to resolution, net = payoff - price - taker fee 0.0695*p*(1-p). Unit = market (mean over sides). Train = oldest 60% of markets, test = newest 40%. Bootstrap 90% CI over markets.
## Net per share (all / train / test, units)
- 0.50-0.60: -0.03 (CI -.09,+.03) / +.01 / -.11 (CI<0, n=8): no edge.
- 0.60-0.70: +0.11 [.03,.19] n=27; train +.08 test +.18. CI wide; +1c slip live: +0.096 [.004,.19].
- 0.70-0.80: +0.19 [.13,.24] n=31; train +.20 test +.17 [.06,.27].
- 0.80-0.90: +0.14 [.11,.17] n=36; train +.15 test +.13 [.05,.17].
- 0.90-0.95: +0.09 n=40 (40/40 wins; CI is degenerate, rule-of-three says true loss rate <=7%).
- Pooled 0.70-0.90, live only, 30 games: +0.169; with +1c / +2c slippage +0.160 / +0.150; test (12 games) +0.142 [.05,.22] / +0.133. Pregame only 6 games (+.17, too few).
- By sport (0.70-0.95, live, +1c): NBA 22 games +0.142, NHL 4 +.17, NFL 3 +.20, ATP 5 +.04, CFB 9 +.006 (CFB/ATP ~0). n too small to filter; do not.
## Verdict
Favourites priced 0.60-0.95 in-game won more often than price implies (win ~86% at 0.70-0.90 vs ~80% priced... net +14-19c/share after fee, survives 2c slippage, positive in both time halves). Consistent with x_fav80/85/90 results. NOT independent of them (same games/era) and n=30-36 games in a ~6-day window, outcomes inferred, first-passage entries assume fill at displayed ask (no size data). Status: PROMISING, UNPROVEN; the 0.70-0.80 band is the new information (x_fav starts at 0.80).
## Spec for ANALYST (default OFF, paper only)
- New arm `x_fav70`: same logic as x_fav80 with fav_th=0.70 (buy in-game favourite at ask once ask>=0.70, hold to redeem; keep existing cap-per-game $5 and redeem rule). Also run beside x_fav80 so the 0.70-0.80 increment is measurable separately (log entry price bucket + result per game).
- Do NOT add sport filter. Do NOT promote before >=60 resolved fav games total; require 0.70-0.80 bucket net CI90 > 0 over fresh games only (post 2026-12-20).
- Data ask: log aggressor side/size and settlement outcome so outcomes are not inferred.
