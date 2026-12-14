# Research index (newest first)
Caveat: web access in this sandbox was limited (some hosts not resolvable); sources read mostly as search snippets. No profit claim here is verified for Polymarket US. Paper-only lab.

## Priority queue (EV x ease)
1. 20261214-toxicity-cooldown.md - cooldown_s / drop_ticks filters (needs bid history in Engine)
2. 20261214-favourite-band.md - min_bid/max_bid/min_spread sweep, arms only (zero code)
3. 20261214-inventory-skew.md - inv_skew_k (likely inert at max_pos 10$ unless raised)
4. 20261214-lead-time-window.md - live_lead_hours sweep + max_lead_hours

## Not simulable now (notes only)
- Polymarket US Market Liquidity Incentive Program / Series-Based MM program (CFTC filing https://www.cftc.gov/filings/orgrules/rules12032662223.pdf): rewards resting size; participants excluded from maker/taker rebates; discretionary. rec has no book depth ('b' rows lack sizes) so reward share cannot be modelled; consider recording bid_sz/ask_sz.
- Fee facts: docs.polymarket.com (DeFi platform, NOT US) say makers pay 0, fee = C*rate*p*(1-p); US schedule unconfirmed (bot assumes theta 0.0695).
- Data gap: no recording yet has enough units (<100), so every test above is underpowered.
