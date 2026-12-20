# Fav stake scaled by price so every game risks the same dollars (x_fav*)
Idea: fav buys at 0.80-0.985 with a flat $order_usd stake: a loss at 0.95 costs 19x a win. Equalize the dollar loss per game instead (fractional-Kelly style: size shrinks as price rises because the payoff per $ shrinks). Targets the loss tail of x_fav80/85 without exits (fav_stop_loss / fav_take style exits are rejected or untested).
Sources: Meister, Kelly in prediction markets https://arxiv.org/abs/2412.14144 (abstract only); general binary-sizing blogs (unverified). No source models late reversals of 90c+ sports favourites; nothing verified for Polymarket US.
Why it might work: the same reversal rate hurts far more at 0.95 than 0.82; flat stake over-weights the high-price, low-payoff buys. Cost: lower volume at high prices, fewer $ won there.
Risks: n is small (~28 fills in x_fav85); the result is variance control, not alpha; may lower total P&L. Report P&L, worst game, and std per game, not just total.
SPEC (Analyst), mode "fav":
- param fav_loss_usd default 0 (off). If >0: stake_usd = min(order_usd, fav_loss_usd / p) (shares = stake/p; loss if wrong = stake). Alternative form fav_size_pow: stake = order_usd * ((1-p)/(1-fav_th))**k, k in {0.5,1}.
- grid fav_loss_usd {2,3,4} (order_usd=5 means p>=0.80 always capped at 4.0 loss only above p=1.0, so use fav_loss_usd {1.5,2.5,3.5}) on x_fav80, x_fav85.
- Data: rec/ b rows + trades + meta result (needs resolutions as in research_fav.py). Fill model unchanged.
- Accept if TEST worst-game loss and per-game std fall by >=25% and TEST total P&L is not lower by more than its CI half-width. Otherwise report as a pure risk knob, no arm.
Expected: P&L roughly flat to slightly lower; max loss per game cut ~40%.
