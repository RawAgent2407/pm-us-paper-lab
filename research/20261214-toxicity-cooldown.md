# Adverse-selection filters: post-fill cooldown + adverse-move pause
Priority 2 (easy, likely highest value for a passive-only fill model).

## Idea
Informed flow hits resting quotes right before price moves. Fills in this paper model occur exactly when a print goes through our bid, i.e. when the market is moving down. Pause buying after (a) our own fill and (b) a recent downward move in the bid.
## Sources
- Bartlett & O'Hara, adverse selection on Kalshi (41.6M trades, informed price impact highest in single-name markets): https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ (summary page could not be fetched from this sandbox; known via search snippet only. Unverified detail.)
- Robust Market Making: to quote or not to quote: https://arxiv.org/pdf/2508.16588
- Market informedness vs MM profitability: https://arxiv.org/pdf/2606.05882
## Why it might work here
Bid-down momentum predicts further drops; filter removes the worst fills. Cheap to test.
## Risks
Removes good fills too; with few trades/day in data the sample is tiny (REPORT has <100 units).
## Spec
Engine needs per-slug history of bids (Engine.book only holds latest; add deque of (t,bid) in Engine.snap and pass `now`/`bid_hist` into strategy or put the check in Engine.allowed()).
- `cooldown_s` default 0: after any fill in slug, no new BUY for cooldown_s seconds; try {60,300,900}.
- `drop_ticks` default 0 (off) with `drop_window_s` = 120: no BUY if bid_now <= max(bid in window) - drop_ticks*0.01; try drop_ticks in {1,2,3}.
- data: rec 'b' rows (timestamped bid) and fills from replay. Nothing new to record.
- Expected: fewer fills, higher P&L per $100 volume; total P&L effect uncertain (could be +).
