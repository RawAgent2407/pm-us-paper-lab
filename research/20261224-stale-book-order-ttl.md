# Stale-book resting-buy TTL (`buy_ttl_s`)
Pass 29, 2026-12-24. Status: WEAK POSITIVE on active_only, null on champion. Own replay, 43 rec files, halting 30 s tick, qc 1.0, halves by file, NO CIs.
## Idea
The bot re-quotes only on a book change. If a market's book goes static while prints continue (or news hits), our resting BUY keeps sitting at the old price and is the stale quote that informed flow picks off. Cancel resting BUYs when the book has not changed for T seconds.
## Sources (all unverified for sports in-play on Polymarket US)
- Bartlett & O'Hara, Adverse Selection in Prediction Markets: Evidence from Kalshi (working paper; 41.6M trades): https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ , https://conference.nber.org/conf_papers/f243677.pdf
- Opinion only, treat as unverified: https://sybilpm.substack.com/p/the-snipers-tax . No empirical data found on maker cancel behaviour in-play.
## Spec
- Param `buy_ttl_s` default 0 (off). Try {300, 900, 1800}.
- Rule: on every trade print for slug, before fills, drop this arm's resting BUY_LONG orders for slug if now - last_snap_time[slug] > buy_ttl_s. SELL orders untouched (exit must stay). Orders are re-posted at the next snap.
- Data needed: rec 'b' times and 't' prints (present). Prototype: research/20261222-scripts/pass29_proto.py (variant ('ttl',T)), output pass29_output.txt.
## Result (qc 1.0)
| arm | T | TRAIN | TEST | thirds | worst | fills | fees |
|---|---|---|---|---|---|---|---|
| active_only | off | +40.9 | -60.8 | -15/+100/-105 | -20.2 | 13466 | 29.4 |
| active_only | 300 | +67.7 | -29.5 | +4/+130/-96 | -20.3 | 15358 | 20.0 |
| active_only | 900 | +61.8 | -41.5 | -1/+129/-107 | -19.9 | 15077 | 20.2 |
| active_only | 1800 | +45.5 | -32.7 | -12/+116/-92 | -19.9 | 13056 | 21.9 |
| champion | off | +17.5 | +10.4 | | -10.1 | 723 | 17.8 |
| champion | 300/900/1800 | +12.4/+19.4/+15.4 | +12.4/+11.2/+10.9 | | -10.1 | -4..-7% | -3..-9% |
## Risks
- Gain on active_only is +20..+30 per half but the last third stays about -92..-107 (tail not cut); fills go UP at 300 s (cancel then re-post changes queue/fill timing in this crude fill model), so part of the gain may be a replay artefact. Not significant without CIs.
- Real WS feed only emits on change, so live behaviour of "static book" equals the recorded one; but cancel/re-post latency is not modelled.
## Expected effect
active_only +20..+30 P&L per half, fees ~-25%; champion ~0. Judge by markout, not P&L alone. Rank: MEDIUM-LOW, cheap (5 lines). Test with +-1 tick and qc 0.25 before any forward arm.
