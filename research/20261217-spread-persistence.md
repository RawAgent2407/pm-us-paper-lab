# Spread persistence: quote only after the wide spread has persisted
Priority 2 (small Engine state, existing rec).
## Idea
A spread that just widened (after a trade or a cancel) is often a stale/transient gap; our improve-by-one-tick quote then sits at the edge of a move. A spread that has stayed >= min_spread for some time is a structural gap where uninformed takers cross. Analogue of requiring quote stability before joining.
## Sources
- Qin & Yang / Dubach microstructure work cited via search: https://arxiv.org/html/2604.24366 (public book feed; order-flow direction noisy, so use book state only, not inferred side). Snippet only. No direct evidence on persistence; this is a hypothesis.
## Why it might work here
Uses only bid/ask history, which rec has. Complements 20261214-toxicity-cooldown (reacts to bid drops) by requiring calm rather than reacting to a drop.
## Risks
Reduces fills; the sim has no queue, so persistence might not matter; snapshot sampling interval of rec limits resolution (check median gap between 'b' rows per market first).
## Spec
- Param `spread_persist_s` default 0 (off). Engine keeps `wide_since[slug]`: set to now when (ask-bid)>=min_spread and bid/ask equal to prior values or spread stays >= min_spread; reset to None when spread < min_spread. strategy BUY only if now - wide_since >= spread_persist_s. Sells unaffected.
- Try {120, 600} s on champion. Also variant `quote_stable_s`: require bid unchanged for s seconds.
- Expected: fills -30..60%; if adverse selection concentrates in fresh gaps, markout(5m) c/share improves by >=0.3c. Otherwise inert/negative. Judge on markout first.
