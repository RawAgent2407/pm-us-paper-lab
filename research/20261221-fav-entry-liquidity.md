# x_fav*: require real trade activity at entry (min recent prints) to cut phantom-price entries
Pass 18. Status: NEW, testable now on rec/ (trades are in rec; same feature as min_recent_trades already in bot.py, just applied to fav mode). Aimed at cutting x_fav losses AND at validity (fav entries on thin markets fill at quotes no real taker would give).
## Idea
fav buys are taker fills at the recorded ask. In a market with no recent prints the ask can be stale or one-sided, so the sim's fill is optimistic and the post-entry reversal rate higher (nobody confirming the price). Requiring N prints in the last W minutes forces entries where the price is being traded. Pass 17 own scan found x_fav-style entries at spread<=1c win 86.7% but only +0.022/$ before fee+slip, i.e. thin edge: any phantom-price entries matter.
## Sources
Price-discovery quality vs volume: "How Efficient Are Prediction Markets? 766M Polymarket trades" https://arxiv.org/pdf/2612.15568 (median sports favourite volume only $37; favourite results reverse under volume weighting) ; Moshrefi sports calibration https://arxiv.org/html/2607.14430v1 . Snippets only; not Polymarket US; unverified.
## Risks
In-game favourites are usually busy, so likely inert (then it is a free validity pass, good). If it removes the winning thin-market entries, the winners were sim artefacts: that is a finding, not a loss.
## Spec
- Diagnostic first: for each x_fav80/85/90/dip entry, count prints in the prior 5 and 15 min; bucket (0-2,3-9,10+), report win rate, P&L and $ per bucket, whole set (n small: report counts, exact CI).
- Params (default off): fav_min_trades=0, fav_trade_win_min=10. Rule: skip the fav entry unless >= fav_min_trades prints in the last fav_trade_win_min minutes. Try fav_min_trades in {3,8,15} x win {5,10}.
- Expected: inert-to-small improvement of worst run; if P&L collapses, the fav winners are not tradeable at that print rate.
