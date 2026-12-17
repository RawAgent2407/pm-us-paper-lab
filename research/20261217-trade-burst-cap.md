# Burst cap: do NOT quote markets with a trade burst (inverse of min_recent_trades)
Priority 1 (one param, uses existing s.tr deque, zero rec change).
## Idea
Repo evidence: `active_only` (min_recent_trades=3, i.e. require activity) is the WORST arm pooled (-27.8 / -50.8, CI spans 0, 4 halts, 98% of one halt from 3 live-sport markets), while removing live markets helps. Hot markets = news/live repricing = informed flow. So bound activity from ABOVE, not only below.
## Sources (snippets only, unverified for Polymarket US)
- Bartlett & O'Hara, Adverse Selection in Prediction Markets: Evidence from Kalshi: https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ (price impact higher in single-name/news-driven markets)
- Burgi/Deng/Whelan, Makers and Takers (Kalshi): https://www.ifo.de/en/cesifo/publications/2026/working-paper/makers-and-takers-economics-kalshi-prediction-market
## Why it might work
Fills are credited on any print through our price; a burst of prints in 30 min means price is moving and our resting bid is hit by the move's leading edge. Cap removes the worst-toxicity tail.
## Risks
Also removes the markets where most fills (volume) happen; may just cut volume. Burst correlates with live sports (already covered by skip_live). Snooping risk: threshold chosen on one regime.
## Spec
- Param `max_recent_trades` default 0 (off). In Engine.allowed(): `if cfg["max_recent_trades"]>0 and sum(1 for t in s.tr[slug] if t >= now - cfg["window_min"]*60) > cfg["max_recent_trades"]: return False` (s.tr keeps only 1h, window_min<=60 ok).
- Arms: champion + max_recent_trades in {15, 40} (window_min 30 default). Pair vs champion.
- Data: existing rec trades. Expected: fills -20..40%; gross per $100 vol up if toxicity concentrated in bursts; total P&L change small (+-$1/run). Judge on P&L per $100 volume and markout (30m) per bucket, not total.
