# Fav price cap and payoff-asymmetry audit (cut the one catastrophic loss in x_fav*)
Priority 4 (ease: easy, param exists: fav_max). Status: UNTESTED; reporting step first.
## Idea
x_fav buys at ask+0.005 up to fav_max=0.985 and holds to the result: at 0.95 one loss erases 19 wins. 17W/0L (+18) so far is consistent with a true win rate of 90-99%. The only lever on the tail is entry price. Quantify break-even win rate by entry bucket and cap the price where EV margin vs. an honest lower-CI win rate is negative.
## Sources
- NFL in-game 80->82%, 90->93%, 70->72% (slightly conservative = favourites slightly underpriced; blog): https://saltroad.substack.com/p/forget-taxes-lets-talk-about-football
- Contrary: reverse favourite bias in EPL markets (Angelini et al, from pass 7); step-like calibration in final 10 min arXiv 2607.14430.
## Spec (Analyst)
- Step 1 (report-only): for every fav entry in replay of all rec, tabulate entry price bucket {0.80-0.85,0.85-0.90,0.90-0.95,0.95-0.985}: n, wins, losses (use the real settle proxy; flag open), break-even win rate = mean entry + fee/share, exact Clopper-Pearson lower 80% bound of win rate; EV per $ at the lower bound.
- Step 2: `fav_max` sweep {0.93, 0.95, 0.97, 0.985(current)} on x_fav80/85/90 (param already exists, no code). Judge earlier-half chosen, later-half reported.
- Expect: cap removes expensive entries that contribute small gain (<5c) but carry full loss; pooled P&L drops by the small gains, worst-case game shrinks. With 17 wins, bound is wide; treat as risk control, not alpha.
## Risks
n<100 units: no statistical conclusion; do not promote on this. Redeem proxy (bid>=0.98) may overstate wins (see fav-redeem-proxy-audit).
