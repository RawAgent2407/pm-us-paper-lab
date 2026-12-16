# 20261216 hypotheses not testable on current rec
(c) favourite-longshot / price-bucket vs realised outcome: rec has NO resolution outcomes, only quotes/prints -> cannot compute realised-vs-price. Needs a resolutions feed (settle prices per slug).
(g) inventory skew / fee-aware minimum edge: bot-internal; fee-aware part is covered by 20261216-min-spread-maker-markout (half-spread must beat ~adverse drift of ~1.5c at spread<1.5c).
(a) mean reversion after big prints / quote jumps: same stale-quote problem as flow-follow; reversal not separable from catch-up without sizes+timestamps of book changes. Data requests: (1) aggressor side + (2) bid/ask sizes in rec; (3) settle outcomes.
