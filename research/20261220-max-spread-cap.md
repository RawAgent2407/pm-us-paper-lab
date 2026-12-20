# Max-spread cap (skip very wide books)
Idea: Strategy only has a MIN spread (min_spread 0.008). Nobody has tested a MAX. Wide spreads in live markets can mean a stale/thin book mid-repricing; our bid+0.001 then sits far from any fair value and fills only when the market gaps through us (adverse fill). Glosten-Harris style decomposition: wide quoted spread contains a large adverse-selection component, but it is also the compensation, so sign is genuinely uncertain.
Sources (search snippets only, unverified for Polymarket US): Glosten & Harris 1988 https://www.acsu.buffalo.edu/~keechung/MGF743/Readings/B3%20Glosten%20and%20Harris,%201988%20JFE.pdf ; Lester et al. (widening spreads are not necessarily bad) https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2018/wp18-20.pdf . No direct test of "tight-only" quoting found.
Why here: 'b' rows give bid/ask for every update. Winners (active_only) are at price extremes where spreads are 1-2 ticks; losers may be the occasional 5-20c gaps.
Risks: wide-spread fills are where the P&L per fill is highest (we buy cheap), so a cap may cut winners. Judge only TEST half, ex-top-3 markets.
SPEC (Analyst, offline replay, no new engine state):
- param max_spread, default 1.0 (off). Rule in strategy(): add `or s.ask - s.bid > cfg["max_spread"]` to the early-return condition (buys only; exits unaffected).
- grid max_spread in {0.03, 0.05, 0.10, 0.20} on active_only, base, x_fav80 (fav: apply to entry only).
- first a diagnostic: bucket fills by spread-at-fill {<=0.01,0.01-0.03,0.03-0.06,>0.06}, report P&L per $100 and markout 300s per bucket; only test the cap if the wide buckets are negative on TRAIN.
- accept if TEST paired vs same arm CI90 excludes 0 or (>=2 adjacent caps all better and worst run not worse).
Needs from rec/: bid/ask per update (present). Expected: +-$5-20 on 25 runs; most likely small negative on active_only (cuts winners). Cheap, so run it.
