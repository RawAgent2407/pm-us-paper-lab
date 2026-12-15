# One-sided order-flow (VPIN-style) gate, using inferred trade side
Priority 2 (cheap, uses existing rec, no sizes needed). Status: UNTESTED.
## Idea
Bartlett & O'Hara find one-sided flow predicts maker losses in single-name markets (not broad-based ones). Our passive bid fills when sellers hit it; if recent prints are overwhelmingly sell-initiated, price is drifting down and our fills are toxic. Pause BUY quotes when signed flow is lopsided against us; pause SELL-side exit asymmetry not needed.
This differs from toxicity-cooldown.md (which keys on our own fill / bid drop in ticks): this keys on aggressor imbalance of ALL prints.
## Sources
- Bartlett & O'Hara 2026 (SSRN WP, unreviewed): https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/
- Easley, Lopez de Prado, O'Hara, VPIN (flow toxicity): https://www.stern.nyu.edu/sites/default/files/assets/documents/con_045576.pdf
## Why it might work here
Engine.trade() already sees every print and the last book. Aggressor side is inferable: print price >= last ask -> buyer-initiated; <= last bid -> seller-initiated; in-between -> ignore (convention check shows only 4 inverted prints, so data is clean).
## Risks
Thin markets give noisy imbalance (few prints); inference misclassifies prints inside the spread; gating also removes profitable fills (it only helps if toxic fills dominate). Single-name vs broad distinction is category-dependent (see category-filter note).
## Spec
- Params (off by default): `flow_window_min=0` (0=off; try {10, 30}), `flow_min_prints=5`, `flow_sell_frac_max=1.0` (1.0=off; try {0.7, 0.8}).
- Engine: per slug keep deque of (t, sign*qty) from trade(): sign=-1 if price <= bid_last, +1 if price >= ask_last. In allowed(): compute sell_vol, buy_vol over window; if prints>=flow_min_prints and sell_vol/(sell_vol+buy_vol) > flow_sell_frac_max -> return False (existing not-allowed path only exits inventory).
- Data needed: rec 't' rows + preceding 'b' rows (have). Replay-deterministic.
- Expected effect: fewer fills, lower adverse drift per fill; net P&L up only if avoided fills had negative markout. Test by arms `flow10_70`, `flow30_80` vs champion; also report fills avoided and their counterfactual markout (see markout diagnostic).
