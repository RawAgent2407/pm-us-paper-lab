# Buy ladder: no averaging down into a falling market (loss cut for active_only/base)
Priority 1 (ease: easy, ~8 lines in strategy/Engine). Status: UNTESTED. Different from mkt_stop_usd (REJECTED: cut winners that dip then revert) and fill_cooldown (time-based, weak): this limits only STACKING at worse prices, never exits or blocks the first entry.
## Idea
The mm rule re-posts BUY at bid+0.001 whenever held*bp < max_pos. In a live game that is repricing down, each fill is followed by a lower bid, we re-buy lower and end with max_pos at a falling price (worst markets -9..-11 were this). A ladder forces each additional buy to be a better price than the last, so a trending-down market fills 1-2 clips instead of filling to the cap; a choppy market (winners) still fills because price returns to the ladder rung.
## Sources (mechanism only; unverified for Polymarket US)
- A-S inventory skew logic (do not add to inventory when price moves against you): https://arxiv.org/pdf/2510.15205 (Toward Black Scholes for Prediction Markets, market-maker handbook; snippet)
- Hummingbot A-S guide: https://hummingbot.org/blog/guide-to-the-avellaneda--stoikov-strategy/
- Simulation evidence that skew reduces inventory risk ~17% and drawdown ~14% at 36% fewer fills with NOT significant P&L change (synthetic flow, weak): https://github.com/Ronak-Mahajan/hft-market-maker . Expect the same here: a risk cut, not alpha.
## Spec (Analyst)
- `ladder_step` default 0.0 (off). Try {0.01, 0.02, 0.04}.
- State per arm/slug: last_buy_px (price of latest BUY fill), reset to None when pos[slug] == 0 (flat).
- Rule in strategy(): if held > 0 and last_buy_px is not None and bp > last_buy_px - ladder_step: omit the BUY order (still post SELL). First entry unchanged.
- Hook: Paper.fill_cb already fires on fills; record price there for BUY_LONG.
- Data: b rows + trades (have). No new recording.
- Run on active_only and base; report per arm: pooled P&L, worst market, #fills, P&L ex-top-3, split by run halves (choose step on earlier half only; report later half).
## Expected effect
Fewer fills (-20..-40%), worst-market loss cut roughly in proportion; mean P&L neutral to slightly +. Honest null/neg plausible: winners in live games also average down. Accept only if later-half paired diff vs same arm CI is not negative AND worst run/market improve.
## Risks
Reduces rebate-free volume that finances fees; may just shrink everything. Do not read a smaller loss on thin-fill arms as edge.
