# Inventory skew on the bid (Avellaneda-Stoikov, long-only form)
Priority 1 (easy, theory-backed). Status: UNTESTED.

## Idea
A-S / Gueant-style MM shifts quotes against inventory so that risk of one-sided accumulation is cut. Bot is long-only: it can only shade the BID down as held inventory rises (the ask is already "sell all held").
## Sources
- High-frequency market-making with inventory constraints and directional bets: https://arxiv.org/pdf/1206.4810
- Cooperative MARL market making on prediction-market books (framing: unwanted inventory + adverse fills): https://arxiv.org/pdf/2610.26789
(Only snippets read; no PM-specific profit evidence. Treat as unverified for this venue.)
## Why it might work here
Fills only come from prints through our price, so we mostly get filled when the price is moving AGAINST us (adverse selection); inventory then sits until the final flatten at last bid minus full taker fee. Shading the bid as inventory grows lowers the cost of the 2nd/3rd lot and reduces adverse fills.
## Risks
Fewer fills -> lower volume; with 10$ max_pos and 5$ order the position is at most 2 lots, so the effect is small. Could be a no-op unless max_pos_usd raised.
## Spec
- param `inv_skew_k` default 0.0 (off).
- rule in strategy(): `frac = held*bp/max_pos_usd`; `bp = round(bp - inv_skew_k*frac*0.01, 3)` (k in ticks-of-1c per full position); k in {1,2,4}. Skip BUY if bp < bid-0.03.
- also try `max_pos_usd` in {10,20} crossed with k, otherwise skew is almost inert.
- data needed: rec b/t only. No new features.
- Expected: P&L per $ volume up slightly (+), volume down. Small effect expected; mainly a risk reducer.
