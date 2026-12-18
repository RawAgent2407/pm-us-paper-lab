# Fav mode: restrict by time to event (capital-time and news-risk)
Priority 2 (ease: high, uses meta event time). Status: UNTESTED hypothesis.
## Idea
Fav entries in long-dated futures (tec-nfl-champ, resolve in months) tie up capital and are marked at bid for months; short-dated games resolve within hours. Separate the two and normalise by days held. Also exclude the last minutes before start (lineup/injury news, widest informed flow) and in-play.
## Sources
- Burgi, Deng, Whelan, favourite-longshot bias on Kalshi (maker/taker model; bias stronger for takers): found via search snippet (ucd.ie WP2025_19 https://www.ucd.ie/economics/t4media/WP2025_19.pdf).
- "The Favorite-Longshot Bias in Prediction Markets: Evidence from Polymarket" https://arxiv.org/pdf/2609.12878 (title only; arxiv.org not fetchable here).
- CONTRARY: Angelini, De Angelis, Singleton find reverse favourite bias (favourites overpriced) in EPL pre-match/in-play markets https://www.ifo.de/DocDL/cesifo1_wp12122.pdf (snippet). So the sign is not settled for sports.
- Bartlett and O Hara, Kalshi adverse selection https://conference.nber.org/conf_papers/f243677.pdf (snippet).
## Why it might work here
Pregame favourite pricing is the setting where FLB-type results apply; in-play and futures behave differently (Angelini et al. contrary evidence for football). Arm comparison by horizon is zero-risk: arms only.
## Risks
Few units (21 games). Splitting by horizon cuts n further; treat as diagnostic. Event time in meta is min(gameStart,endDate) so for futures it is the end date.
## Spec
- Params: fav_max_days_to_event (default None=off; try 1, 3, 30), fav_min_lead_min (default 0; try 0, 30, 120: no new fav entry if event starts within this many minutes).
- Rule: allow fav buy only if fav_min_lead_min*60 <= ev - now <= fav_max_days_to_event*86400, where ev = meta[slug].
- Report per-arm P&L per $-day (sum position_usd * hours_held / 24) in addition to P&L.
- Arms: x_fav80_d1 (1 day), x_fav80_d30, x_fav80_lead30. Cap is 14 arms (11 used): add at most 2.
- Needs: meta event times (present). Expected effect: removes capital-lock noise; no claim of added edge. If d1 beats d30 per $-day over >=30 events consider keeping d1 only.
