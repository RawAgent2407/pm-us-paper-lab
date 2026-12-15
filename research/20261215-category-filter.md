# Market-type filter by slug prefix (single-name/binary vs broad/ladder markets)
Priority 3 (zero engine code beyond a prefix check; overfit risk high). Status: UNTESTED.
## Idea
Adverse selection differs by market type (Bartlett & O'Hara: single-name markets carry more informed flow than broad-based). Current worst markets in REPORT.md are opdc-trump-resig, tec-nfl-mvp-*, tec-nfl-dpoy-*, aimrc-*, tac-oscars-* : mostly single-name outcome contracts in politics/awards with news-jump risk, whereas sports totals/spreads may be broader. Slug prefix (opdc/tec/aimrc/tac/...) is an observable category proxy.
## Sources
- Bartlett & O'Hara 2026 (SSRN WP, unreviewed; snippets only): https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/
- Prefix-to-category mapping is our own observation of slugs, not a documented scheme (unverified).
## Risks
Choosing prefixes from the same sample that showed losses is data snooping; with 164 units and heavy-tail P&L (howlut +4.63 in one market) any result is fragile. Must use out-of-sample split by run, not by market.
## Spec
- Params: `slug_deny_prefix=[]` and `slug_allow_prefix=[]` (empty=off). In allowed(): False if slug startswith any deny prefix, or allow list non-empty and no match.
- Analysis step first (no code): group per_market P&L, fills, fees by prefix across all results/*.json; report sign-consistency of each prefix across >=3 separate runs. Only prefixes negative in >=3 runs and with >=15 units get a deny arm.
- Evaluate on later runs only (train on runs 1-3, test on run 4+). Expected effect: removes a few chronic loss markets; modest, mostly variance reduction.
