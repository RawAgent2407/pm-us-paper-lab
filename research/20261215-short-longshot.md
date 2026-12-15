# Quote the SHORT side (sell-YES / buy-NO) in longshot markets
Priority 1 by expected value (structural edge), medium effort (Engine change: negative inventory). Status: UNTESTED.
## Idea
Literature says the edge in prediction-market making comes from the favourite-longshot / YES-overbetting bias: retail takers overpay for low-probability YES, so a maker who SELLS YES (or buys NO) at low prices is paid for it. The current bot is long-only, so in longshot markets (bid < ~0.30) it only ever buys the overpriced side. Add a mirrored quote: offer YES at ask-1tick with no inventory (i.e. open a short), buy back at bid+1tick.
## Sources (snippets only; fetch of full texts was blocked in this sandbox)
- Burgi, Deng, Whelan, "Makers and Takers: The Economics of the Kalshi Prediction Market" (CEPR DP20631 / CESifo WP12122): https://www.ifo.de/DocDL/cesifo1_wp12122.pdf - low-price contracts win far less often than price implies, bias much stronger for takers than makers (VoxEU summary: takers ~-32% avg, makers ~-10%). Kalshi fee regime studied charged takers only; Polymarket US differs.
- Bartlett & O'Hara 2026 (SSRN WP, not peer reviewed), "Adverse Selection in Prediction Markets: Evidence from Kalshi": https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ - makers earn ~2x per contract, attributed to YES overbetting in markets that mostly settle NO.
## Why it might work here
Prior research favourite-band.md restricts the long side to 0.10-0.90; this is the complementary, different test: the longshot side where takers lose, from the seller's perspective. Fill model already requires a real print at/above our ask, so fills come only from actual YES buyers.
## Risks
- Both papers are Kalshi, not Polymarket US; bias magnitude unverified here. Whelan-type results are about SETTLEMENT outcomes; this bot flattens at the bid long before settlement, so the realised edge is a mark-to-market drift edge, much weaker than settlement edge (honest: could be ~0).
- Short exposure to a 0.05 -> 0.30 jump (news) is a loss of 5x the credit. Cap per-market short notional.
- Needs confirmation that US venue allows opening a short via BUY_SHORT (paper only anyway).
## Spec
- Params (default off): `short_max_bid=0.0` (0 = off; try {0.20, 0.30}), `short_min_bid=0.03`, `short_max_usd=5.0` (max short notional = qty*(1-p), the collateral at risk), `short_min_spread=0.008`.
- Rule in strategy(): if s.bid <= short_max_bid and s.bid >= short_min_bid and spread >= short_min_spread and (-held)*(1-ap) < short_max_usd: add Order(SELL_LONG-open, ap=ask-0.001, qty=int(order_usd/ap)); if held < 0 add BUY (cover) at bp=bid+0.001 for abs(held). Keep long-side logic unchanged (no mixed long+short in same market).
- Engine: allow Paper.pos negative only for the new order type; on_trade/on_snap mirror existing logic (short opens fill when print >= ap; covers when print <= bp). Settle: flatten shorts at last ASK with fee theta*q*a*(1-a); equity = cash + q*last_bid for longs, - |q|*last_ask for shorts. Add `short_fills` to results.
- Data needed: rec 'b' and 't' rows only (already recorded). No sizes needed.
- Expected effect: if the bias exists, positive gross edge per short fill (several ticks of drift favouring the seller) minus small flatten fee (fee ~ p(1-p) is tiny at p<0.2: ~0.0556*... = theta*0.16 ~ 0.011/contract at p=0.2, ~0.0033 at p=0.05). Arms: `short_lo` (short_max_bid 0.20), `short_mid` (0.30), each vs champion, paired per market. Verdict needs >=100 units; report short-side P&L separately.
