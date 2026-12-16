# Variance-scaled sizing / position cap (Avellaneda-Stoikov for binary contracts)
Priority 3. Status: UNTESTED. Likely small at max_pos 10$.
## Idea
Binary-contract inventory risk is proportional to p(1-p) and shrinks toward 0/1 (Feil & Nendel); Dalen applies the A-S reservation quote in logit units, so risk per $ is not constant across price. Current sizing is flat $5/order and $10 cap at any bid in [0.10,0.90]. Scale size and cap by inverse variance: bigger where p is extreme, smaller near 0.5.
## Sources
- Feil & Nendel, Optimal Market Making in Prediction Markets: https://arxiv.org/pdf/2607.17991 (abstract/snippet only; host not fetchable)
- Dalen, Toward Black-Scholes for Prediction Markets: https://arxiv.org/pdf/2510.15205 (snippet)
- Related prior spec: 20261214-inventory-skew.md (price skew); this one is size-only, no quote change.
## Why it might work
Equalises $-at-risk per fill; the fee on flatten is also p(1-p)-weighted so cheap contracts carry less fee per $ of risk. Bounded effect since mostly changes sizes.
## Risks
Larger size at 0.10-0.20 is the favourite-longshot region where adverse outcomes are binary (price to 0). Risk of increased tail loss; keep clip. Interacts with max_exposure_usd 25.
## Spec
- `var_size_k` default 0.0 (off); try {0.5, 1.0}.
- Rule: f = clip((0.25/(bp*(1-bp)))**k, 0.5, 2.0); order qty = max(1,int(order_usd*f/bp)); position cap held*bp < max_pos_usd*f. Exposure limit unchanged (global safety, do not touch).
- Data: none new (quote price only).
- Expected: P&L scales with f; pnl per $100 volume should be roughly unchanged unless edge differs by price band; use per-$ volume metric, not total pnl. Judge by pnl_per_100_vol across bid bands, not by absolute P&L.
## Note on signed-flow-filter (earlier spec)
Dubach (arXiv 2604.24366 v1) reports trade-direction inference from the public Polymarket feed matched on-chain truth only ~59% of the time (dropped in v2; contested). Treat inferred aggressor side with that error rate before building flow filters on it.
