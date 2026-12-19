# x_fav* drill + redeem-proxy audit (2026-12-19 20:40 pass, 24 rec files, 23 results runs)
Method: results/*.json per_market P&L for x_fav80/85/90 (10 runs each, unit = game), bootstrap 90% CI over games; rec b-rows for aec-* markets with bid>=0.98 (bot's game-decided redeem rule, bot.py:131/188) to check whether a 0.98 bid ever reverses. Offline only, simulator P&L (fees/slippage included), no live claim.
## x_fav numbers
- x_fav80: 19 games, +10.9, 16 wins, CI90 [5.4,15.7]; x_fav85 18 games +8.1 [3.2,12.0]; x_fav90 18 games +4.8 [0.1,7.9]. Halves by time (first/second): 4.9/6.0, 2.8/5.4, 1.1/3.7 - both positive. Train/test split impossible: fav arms exist only in the newest 10 runs (all 'test' era), so there is no out-of-sample test other than forward.
- Losses: gonvil-sanfue (ATP #NO) -1.6..-2.0 in all three, nhl-chi-ott -0.1, cfb-iowa-tenn -0.9 (still open pos, marked to bid, unresolved). Avg win 0.84/0.64/0.43 per $5 -> win +9-17% vs loss up to -40%. Edge is a 80-85% win rate being enough; 3 losers out of 19 is the whole margin.
- By sport (x_fav80): NBA 8 games +7.2, CFB 4 +1.8, ATP 2 -0.9, NHL 2 +1.0, NFL 1, CBB 1, ITF 1. n too small for any sport filter. REJECT sport filter.
- Higher threshold (90) earns less and does not avoid the ATP loss: no support for raising fav_th.
## Redeem-proxy audit (validity of the +)
17 aec markets reached bid>=0.98 in rec; 17/17 ended with bid>=0.97 (final bid .98-.995). 4 dipped below 0.95 afterwards (min 0.59 mia-chi, 0.93-0.94 others) but recovered. So the 'redeem at 1.0 on bid>=0.98' proxy matched the final state in 17/17 (rule of three: true reversal rate could still be up to ~16%). Caveat: rec ends before settlement for some; dips like 0.59 show thin/stale bids, a real redeem price may differ. Verdict: proxy NOT contradicted; fav result stays unproven (n=19, one era, same 10 runs).
## Verdict
No new filter survives. Do not tune fav_th / sport. Only action: keep x_fav80 running forward and require >=60 games before any promotion (at 84% win, CI on win rate is still [66%,94%]). Optional ANALYST add (reporting only): log entry price and redeem-vs-final-bid per fav game so reversals are measured, not inferred.
