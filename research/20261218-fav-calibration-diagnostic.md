# Fav-mode calibration table (reporting only, no strategy change)
Priority 1 (ease: high, no engine change). Status: UNTESTED. Unverified for Polymarket US.
## Idea
x_fav80/85/90 show 17W/0L on 21 games, but wins at entry ~0.82 pay ~18c and a loss costs ~82c, so 0 losses in 17 is weak evidence (Analyst already flagged). The decisive quantity is realised win rate vs entry price. Report it, with exact intervals, before any fav arm is promoted or tuned.
## Sources
- Burgi, Deng, Whelan, favourite-longshot bias on Kalshi (maker/taker model; bias stronger for takers): found via search snippet (ucd.ie WP2025_19 https://www.ucd.ie/economics/t4media/WP2025_19.pdf).
- "The Favorite-Longshot Bias in Prediction Markets: Evidence from Polymarket" https://arxiv.org/pdf/2609.12878 (title only; arxiv.org not fetchable here).
- CONTRARY: Angelini, De Angelis, Singleton find reverse favourite bias (favourites overpriced) in EPL pre-match/in-play markets https://www.ifo.de/DocDL/cesifo1_wp12122.pdf (snippet). So the sign is not settled for sports.
- Bartlett and O Hara, Kalshi adverse selection https://conference.nber.org/conf_papers/f243677.pdf (snippet).
## Why it might work here
Fav-mode edge exists only if true win prob > entry price + fee. A bucketed calibration table is the direct test, and it tells how much data is needed.
## Risks
Resolution is proxied by settle(resolve) (Analyst flag); open positions are not resolved. Games within one event are correlated, so count independent EVENTS, not markets. Selection: only markets that were ever quoted.
## Spec (reporting; new script research_fav_calib.py or extra section in research_fav)
- Per fav entry (arm, slug, entry_price, event_id = slug minus market suffix / same gameStartTime+prefix, resolved_yes in {1,0,open}).
- Buckets by entry price: [0.80,0.85), [0.85,0.90), [0.90,0.95), >=0.95. For each: n_entries, n_events, wins, win_rate, Clopper-Pearson 90% lower bound on win rate, mean entry price, edge = win_rate - mean_entry - fee_per_share(0.0695*p*(1-p) only if taker entry), and break-even win rate.
- Print "events needed to detect +3c edge": n ~ (1.64 * sqrt(p(1-p)) / 0.03)^2 (about 380 at p=0.85). State plainly if n_events is below it.
- Also report the sum of (1-p) loss if the single worst bucket had 1 upset.
- Default-off: nothing to switch; it is output only. Needs rec meta event times + trades/book (present). Expected P&L effect: none; it prevents promoting on 17 wins.
