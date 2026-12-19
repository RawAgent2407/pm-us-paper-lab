# Realized-volatility gate (live-game regime filter for maker buys)
Priority 2 (ease: medium: needs a rolling mid history per slug in Engine). Status: UNTESTED.
## Idea
In live games, mid jumps on scores (Run 21: base lost -9.9/-10.2/-9.4 on exactly the games where active_only won +17/+7.7/+7.0, so the same game is a lottery in both directions). A gate on short-horizon realized mid movement skips buying while the market is "repricing", independent of the recent-trade-count filter. Different from toxicity-cooldown (drop-only, tick-based) and trade-burst-cap (count-based): this uses range of mid over a window, symmetric.
## Sources (mechanism, unverified)
- Volatility peaks near 50/50 and rises toward resolution: https://www.alphaxiv.org/abs/2607.08199.md (snippet)
- Stale-quote exposure after live information shocks: https://sportsdata.io/case-study-market-making (vendor, promotional)
- Avellaneda-Stoikov reservation price / spread scale with sigma^2: https://arxiv.org/pdf/1009.1446.pdf (snippet; standard result)
## Spec (Analyst)
- `rv_win_s` default 0 (off); try 300. `rv_max` default 1.0 (off); try {0.03, 0.06, 0.10}.
- Keep deque of (t, mid) per slug, mid=(bid+ask)/2, from b rows. rv = max(mid)-min(mid) over last rv_win_s. If rv > rv_max: allowed=False for buys (sell-only) until rv <= rv_max (no latch).
- Run on active_only and base. Mark non-live markets as controls (should be inert; if not, the gate is acting as a generic spread filter).
- Needs from rec: b rows only.
## Expected effect
Fewer fills right after a repricing; lower fill count, lower variance. Gain only if post-jump fills have negative markout (the existing markout arrays by MARKOUT_H can show this FIRST: bucket fills by rv at fill time and compare markout). Run that bucket diagnostic before the arm.
## Risks
Could remove the profitable passive fills (active_only's winners may be exactly in volatile live games). Treat as a symmetric test: if rv>th fills have POSITIVE markout, the finding is that the winners come from volatility and the gate is wrong.
