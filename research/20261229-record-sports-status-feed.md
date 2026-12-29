# DATA request: record the sports status/score feed alongside rec/ (enables the only untested lever: pull quotes on score jumps)
Pass 49. Status: NOT tested (rec/ has bid/ask/trades only). Web finding is UNVERIFIED (third-party guides, not official docs).
## Idea / sources
Third-party guides state a public feed `wss://sports-api.polymarket.com/ws` with live game status/score, usable as an early signal to pull quotes; and that Polymarket US rejects new orders / cancel-replaces not processed within 5 s under high latency (pure cancels never rejected).
- https://agentbets.ai/guides/polymarket-us-api-guide/
- https://www.polytest.io/blog/polymarket-websocket-guide
- https://blog.predictefy.com/polymarket-us-api
- Cancel latency 716ms->3.9ms is the INTERNATIONAL NEX engine (secondary report), not proven for US.
## Why it might work here
Passes 40-47 exhausted bid/ask-only levers. Our losses are single-game whipsaws (CFB/NFL, run 55/59). A score-change timestamp lets us test: pause BUYs for N s after a score event, and measure post-event markout of our resting bids (true adverse selection) instead of inferring it from price moves.
## Spec (recorder, not strategy; Analyst/Manager decide)
- Recorder only: append `{t, game_slug_or_id, status, score_home, score_away, period, clock}` per change to rec/<run>.sports.jsonl. Paper-only, read-only public feed, no keys. First verify the endpoint exists/is reachable from the runner; if not, log "unavailable" once and stop (do not guess).
- Later strategy param (default off): `score_pause_s` = 0; rule: no new BUY and cancel resting BUYs on markets of a game for `score_pause_s` after any score change; try {30,120,300}.
- Needed from rec/: join by game/slug to existing bid/ask/trade stream; measure bid fills within 60 s after score events vs baseline.
## Risks
Feed may be absent/unofficial for US; game-id to slug mapping may be fiddly; needs several weeks of recording before any test has power (event count small).
## Expected effect / priority
Cannot be estimated until data exists. If adverse selection is concentrated in score events, it cuts the tail of x_ao_* and champion. MEDIUM value, LOW cost (recorder only). Needs no sim change.
