# Do not buy after the bid has already run up (chase gate) - active_only / base loss cut
Pass 16. Status: NEW, testable on existing rec/ (b rows with timestamps + trades). Not the same as toxicity-cooldown (that is DOWN-move/post-fill).
## Idea
Buying at bid+0.001 right after a fast rise means paying for news already priced and exposing to mean-reversion/score-reversal. Losers like aec-atp-*-2026-12-20 (-13.1) and aec-nba-tor-cha (-5.3) may be entries after a spike. Sign is UNKNOWN: winners at price extremes may be momentum (favourites keep rising, see fav results), so run the diagnostic first and let it decide; this spec tests both directions.
## Sources (snippets only, unverified for Polymarket US)
- Moshrefi, arXiv 2607.14430 (step-like calibration in last minutes of sports markets): https://arxiv.org/abs/2607.14430
- Bartlett & O'Hara, informed flow/adverse selection on Kalshi: https://conference.nber.org/conf_papers/f243677.pdf
- Search snippet (one of arXiv 2604.10005 / 2605.00864 / Angelini et al.; exact paper not identified): late surprise news is under-reacted by the market in-play, which argues FOR momentum (the opposite sign). Hence two-sided test.
## Why it might work
Fills in this sim happen when prints hit our bid; after a run-up, the next print through the bid is a reversal. Pure price-history feature, no external data.
## Risks
Likely cuts the same extreme-price winners (022/023/024 all showed that). Expect null or negative; the diagnostic is cheap and rules it out. Snooping: 2 params x 3 values, judge TEST half only after picking on TRAIN.
## Spec
- Diagnostic (no strategy change): for every sim BUY fill on base and active_only, compute dB = bid_at_fill - bid 300s earlier (from rec b rows of that slug; skip if no row within window). Bucket dB: <=-0.05, (-0.05,-0.01], (-0.01,+0.01), [+0.01,+0.05), >=+0.05. Report n, markout at +5/+15 min (use existing markout code) and P&L per fill per bucket, per half (50/50 by file). Proceed only if some bucket has negative mean markout with CI90 excluding 0 in TRAIN and same sign in TEST.
- Params (default off): trend_win_s=0 (off); trend_up_max=None. Rule: block BUY when bid_now - bid(now - trend_win_s) >= trend_up_max. Try trend_win_s in {120,300,900} x trend_up_max in {0.02,0.04,0.08}. Mirror variant trend_dn_max (block when dropped >= x) only if diagnostic shows negative low buckets.
- Needs: Engine per-slug deque of (t,bid) (same structure toxicity-cooldown needs); no new recording.
- Expected effect: fewer fills, maybe +10..+30 on base over 28 files; active_only likely -; accept only if paired CI90 TEST >= 0 AND worst run not worse.
