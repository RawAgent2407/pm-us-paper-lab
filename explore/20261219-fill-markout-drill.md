# active_only fill-level 5m markout drill (2026-12-19 16:40 pass)
Method: 8,710 active_only fills (results/*.log.jsonl) joined to rec mid at fill and fill+5m (mid = (bid+ask)/2, last quote <10 min old). Train = oldest 60% of fills by time, test = newest 40%. Slices: market prefix, price bucket, 4h UTC block, spread at fill, sport. Bootstrap 90% CI per fill (cents) and clustered by slug ($). Markout is gross of fees (maker fills ~0 fee in sim). Script: explore/20261219-fill-markout-drill.py. Offline only.
## Numbers
- Overall: +44 train / +53 test $ (5m markout, qty-weighted); test CI [17,96] over 46 slugs; train CI crosses 0.
- Price bucket: no bucket negative in both halves with CI excluding 0 (0.8 bucket -1.0c train / +0.7c test; flips).
- Sport: nba +0.45c/+0.10c, others tiny n; non-game prefixes (aimc -14c, pnwpc -6.7c train only, n<20; none in test) => consistent with 12:40 drill but fills too few to confirm.
- Hour block 04-08 UTC: +0.8c / +1.5c (both CI>0, n=2235/801) = the only slice positive in both halves; 12-16 UTC negative in train (-1.3c) but n=11 in test. Not actionable (US evening games, i.e. just where games are).
- Spread at fill: >=3c +1.3c/+2.9c per share (CI>0 both halves, per fill). But in $ cluster-bootstrap: >=1.5c train -$20 (CI [-95,+42]) vs test +$79; <1.5c train +$68 vs test -$25. SIGN FLIPS => min-spread idea again NOT robust (matches 20261216-min-spread-robustness).
- Side asymmetry (buys +2.4c, sells -2.3c in both halves) is an artefact of mid-series/side mapping (sells realized as flatten/exit and drift), not an edge; not used.
## Verdict: nothing survives. No new filter spec. Rejected: min-spread-at-fill (dollar-weighted flips), price-bucket and sport filters (CI incl 0), hour (confounded with game schedule).
## Remaining blocker
Need per-fill logs with entry/exit tagging and settlement outcomes to decompose realised P&L (not just 5m markout) by time-in-game.
