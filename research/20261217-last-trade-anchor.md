# Last-trade anchor: do not bid above the last print
Priority 2 (small Engine state, existing rec trades). Status: UNTESTED, hypothesis.
## Idea
We bid at best_bid+0.001. If the most recent real trade printed below our would-be bid, the market is trading down through the bid (bid-ask bounce already resolved to the downside / sellers hitting). Our paper fills happen only on prints <= our price, so every fill is by construction a print at or below our bid: conditioning on the last print being already below the bid selects continuation of downward drift (adverse). Conversely requiring last_print >= bid means we only join when the print tape supports the level.
## Sources
- Bartlett & O'Hara, adverse selection on Kalshi (one-sided flow predicts maker losses in single-name markets): https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ and https://conference.nber.org/conf_papers/f243677.pdf (snippets/abstract only).
- Optimal MM in prediction markets (Feil & Nendel): https://arxiv.org/pdf/2607.17991 (illustrative parameters). No direct source for this exact rule: hypothesis.
## Why it might work here
Uses only data in rec (trade prices with timestamps). Cheaper than side inference (rec lacks aggressor side). Targets the same toxic-flow mechanism as toxicity-cooldown and trade-burst-cap but via level, not time.
## Risks
Sim fills require prints <= price, so the filter may simply remove most fills (inert or pure abstention; judge per $100 volume and markout, not total P&L). Last print may be hours old in thin markets: add staleness limit.
## Spec
- Param `anchor_slack` default None (off). Engine keeps `last_print[slug]=(price,ts)`. BUY only if last_print exists, now-ts <= 1800 s, and last_print.price >= bp - anchor_slack. Try anchor_slack in {0.0, 0.01}. Sells unaffected.
- Needs: trade price + ts per slug in Engine (already feeds Paper.on_trade). No new rec fields.
- Expected: fills -30..70%; if effect is real, per-$100-volume P&L improves >= +0.5 and markout(5m) improves; if P&L only improves via fewer trades it is abstention (do not promote).
