# Top-of-book size imbalance gate on BUY quotes
Priority 1 (new signal; needs 1-line recording change on main).
## Idea
Skip/withdraw the BUY when the bid side is thin relative to the ask side: order-flow/queue imbalance predicts the next price move, and our passive bid fills precisely when price moves down.
## Sources
- Cont, Kukanov, Stoikov, The Price Impact of Order Book Events (equities, linear OFI->price change): https://arxiv.org/pdf/1011.6402
- Lehalle & Mounjid / Oxford imbalance & adverse selection: https://arxiv.org/pdf/1610.00261 ; Market Maker's Dilemma (fill likelihood anti-correlated with post-fill return, lean against imbalance): https://arxiv.org/html/2502.18625v2
Evidence is equities/crypto only, not Polymarket US; unverified here. Blog claims ignored.
## Why it might work here
Snap already carries bid_sz/ask_sz (marketDataLite bidDepth/askDepth, bot.py lite_to_snap) but rec 'b' rows drop them, so it was never testable. Thin bid + deep ask = downward pressure = adverse fill.
## Risks
Depth fields may be total-book depth not top-level size (check field semantics); small N; may remove most fills.
## Spec
- Recording (main, Analyst): add "bs": sn.bid_sz, "as": sn.ask_sz to the 'b' rec row (bot.py ~line 196) and have replay.py rebuild Snap with them. Needed before any test; collect >=6 runs.
- param `imb_min` default -1.0 (off). imb = (bid_sz-ask_sz)/(bid_sz+ask_sz) (0 if both 0). Rule in strategy(): no BUY if imb < imb_min. Try imb_min in {-0.3, 0, 0.3}. Sells unaffected.
- Expected: fewer fills, higher P&L per $100 volume (~+0.3-1c/share conditional on signal working); total P&L uncertain.
