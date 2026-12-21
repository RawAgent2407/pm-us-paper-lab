# active_only / base: no new buys right after the spread widens vs its own recent median (liquidity-withdrawal signal)
Status: spec (pass 19). Aimed at active_only / base losing markets (live games, news jumps). Partial overlap with spread-persistence (20261217): that one needs a gap to be OLD; this one blocks buys when the gap is NEW relative to the market's own normal spread.

## Idea
Makers withdraw/widen quotes just before or after informative events (goal, injury, score swing); quoting a bid into a freshly widened book is the toxic fill. Market-making literature treats spread widening and one-sided depletion as an adverse-selection proxy (Glosten-Milgrom family; Bartlett & O'Hara on Kalshi adverse selection https://conference.nber.org/conf_papers/f243677.pdf). Snippet-level evidence only, unverified for Polymarket US.

## Spec
Parameters: `wide_k` (default 0 = off) in {1.5, 2.0, 3.0}; `wide_win_min` default 30; `wide_block_s` default 120.
Rule: per slug keep (t, spread=ask-bid) for the last wide_win_min minutes (a deque like Engine.mids). median_spread = median of those samples (require >=10 samples, else no block). If current spread >= wide_k * median_spread AND current spread >= min_spread + 0.01, block BUYS for wide_block_s seconds from the first such snapshot (sells/exits unchanged, like allowed=False). Applies to all quoting arms; run on base, active_only, champion, x_live_ms02 (not fav arms).
Data: rec 'b' rows (bid/ask) only; no sizes needed. Diagnostic first (no code in bot): bucket existing sim buy fills by spread/median_spread at fill time and report 60 s / 300 s markout and P&L per bucket; proceed only if the top bucket has negative markout in BOTH halves.
Expected effect: removes some fills (diagnostic needed); P&L effect unknown. Judge on worst run and with the halting replay from changes/036 (replay without halt overstates active_only, per pass 36). Reject if TEST fills fall >50% for a gain explained by fill count alone (as in 033).
Risks: this widening is also when queue-front fills are rich (wide spread = higher edge per fill); a null or negative outcome is plausible.
