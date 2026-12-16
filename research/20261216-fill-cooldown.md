# Post-fill buy cooldown (no averaging into a moving price)
Priority 4 (ease: high, evidence: weak). Status: UNTESTED.
## Idea
After a BUY fill in a slug, stop re-posting the bid for N seconds. A fill often means flow is pushing price down; immediately re-quoting at the new, lower bid stacks inventory into a run. Distinct from toxicity-cooldown (triggered by bid drops, not own fills).
## Sources
- Adverse selection and fill timing in limit orders (fills carry negative conditional drift): https://arxiv.org/pdf/2612.12087 (preprint, snippet only)
- Informed single-name flow, Kalshi: https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/
## Risks
Cuts fills (the P&L source) and rebuy of mean-reverting noise; could be zero or negative. Max_pos 10 USD already limits stacking to ~2 orders, so effect may be inert.
## Spec
- `fill_cooldown_s` default 0 (off); try {60, 300, 900}.
- Engine: Paper.fill_cb already fires per fill; record t_last_buy[slug]; strategy() skips BUY while now - t_last_buy < fill_cooldown_s (SELL unchanged).
- Data: rec 't'/'b' timestamps suffice.
- Expected: fewer fills (-20..50%), per-fill markout better; total P&L ~0 +/-; judge by P&L per $100 volume and markout, not total.
