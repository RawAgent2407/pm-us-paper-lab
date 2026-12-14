# Price band: quote favourites, avoid mid-price (fee + favourite-longshot)
Priority 3 (trivial: existing params, plus one new side param).

## Idea
Kalshi study: both makers and takers lose on longshots; bias strongest for taker-accepted prices; makers lose ~10% avg vs takers ~32% (overall negative, mostly longshot-driven). Also our modelled exit fee theta*p*(1-p) peaks at p=0.5 (1.7c/share at theta .0695), so mid-priced inventory is the costliest to flatten. So bias quoting to high bids.
## Sources
- Makers and Takers: Economics of Kalshi (Burgi, Deng, Whelan): https://www.ifo.de/en/cesifo/publications/2026/working-paper/makers-and-takers-economics-kalshi-prediction-market ; VoxEU summary https://cepr.org/index.php/voxeu/columns/economics-kalshi-prediction-market (figures differ across versions, ~-20% to -22%; Kalshi, not Polymarket US).
## Why it might work
Buying favourites near 0.80-0.90 avoids paying longshot premium; flatten fee at 0.85 is 0.0695*.85*.15=0.9c vs 1.7c at 0.5. 
## Risks
Favourite spreads often 1 tick (< min_spread) -> no quotes; a favourite that loses costs 85c. Tail loss, small N.
## Spec (no new code beyond what exists, arms only)
- Arms via existing params: `min_bid` in {0.30,0.50,0.65} with `max_bid` in {0.90,0.95}; and a sweep of `min_spread` in {0.008,0.015,0.025}.
- Note flatten fee only hits leftover inventory; real maker-exit fee is 0 on exchange per docs: makers never charged (Polymarket docs, DeFi platform: https://docs.polymarket.com/trading/fees ; US rulebook filings not confirmed). Treat eval as conservative.
- Report P&L split by entry price bucket (0.1-.3,.3-.5,.5-.7,.7-.9) from analyze.py per_market; needs fill price logged (already in log fill events).
- Expected: lower variance, modest + P&L per volume; unproven here.
