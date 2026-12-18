# Fav mode: rest the bid below the touch to improve entry price
Priority 3 (ease: medium). Status: UNTESTED hypothesis.
## Idea
Every cent of better entry price on a fav buy is pure edge when the win rate is fixed (breakeven win rate = entry price). Resting k ticks under the best bid buys on dips from impatient sellers; fills fall but price improves. Selection risk: the dip fill may be informed (injury) so win rate in filled cases may fall.
## Sources
- Burgi, Deng, Whelan, favourite-longshot bias on Kalshi (maker/taker model; bias stronger for takers): found via search snippet (ucd.ie WP2025_19 https://www.ucd.ie/economics/t4media/WP2025_19.pdf).
- "The Favorite-Longshot Bias in Prediction Markets: Evidence from Polymarket" https://arxiv.org/pdf/2609.12878 (title only; arxiv.org not fetchable here).
- CONTRARY: Angelini, De Angelis, Singleton find reverse favourite bias (favourites overpriced) in EPL pre-match/in-play markets https://www.ifo.de/DocDL/cesifo1_wp12122.pdf (snippet). So the sign is not settled for sports.
- Bartlett and O Hara, Kalshi adverse selection https://conference.nber.org/conf_papers/f243677.pdf (snippet).
## Why it might work here
Sim already treats fills conservatively (print at or below our price). Fav mode holds to resolution so no flatten fee: entry price is the main lever.
## Risks
Adverse selection concentrates exactly in the fills we get (filled only when price drops). Needs markout and win-rate per fill, not per attempt. Fewer fills makes n smaller.
## Spec
- Param fav_bid_depth_ticks default 0 (= current). Try 0, 2, 5 (tick = 0.001 in strategy(); check actual tick in fav code). Bid = best_bid - k*tick, still require >= fav_th.
- Compare arms by (win rate - mean entry price) and fill rate, not total P&L. Expected: fill rate -30..-70%; mean entry price -1..-3c; edge per share up only if win rate drops less than the price gain.
- Needs: nothing new in rec.
