# Last-trade recency gate (max age of last print)
Idea: active_only requires >=3 trades in 30 min but a market that traded 5 times 28 minutes ago and then went silent still passes. Fills come from real prints, so quotes in a market with no print for minutes earn nothing yet carry stale-mark risk (inventory marked at last bid). Require the last trade to be fresh: buy only if now - last_trade_ts <= last_trade_max_age_s.
Sources: none specific (analyst/own reasoning); VPIN-type flow-intensity ideas in Bartlett & O'Hara https://conference.nber.org/conf_papers/f243677.pdf . Unverified for Polymarket US.
Relation to covered items: activity-threshold-sweep varies COUNT/window; this varies RECENCY and is complementary; run after it so plateau info is shared.
Risks: winners are 2-3 live games, all very active, so gate is probably inert on them; its value is trimming dead-market stale fills. Little upside, low cost.
SPEC (Analyst):
- param last_trade_max_age_s default 0 (off). In Engine.allowed (where min_recent_trades is checked) add: require a trade print for this slug with now - ts <= value.
- grid {60, 180, 600} stacked on active_only and on x_fav80 (entry only, in-game).
- report fills and P&L per $100 for removed fills (what the gate would have blocked) split by TRAIN/TEST; accept only if removed fills have negative markout 300s on TRAIN and TEST.
Needs from rec/: trade prints with timestamps (present). Expected: +-$3-10; likely small positive on stale fills, null on winners.
