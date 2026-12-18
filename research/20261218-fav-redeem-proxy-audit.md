# Fav mode: audit the "bid>=0.98 means decided" settlement proxy (reporting only)
Priority 1 (ease: easy, zero strategy change). Status: UNTESTED; protects the only non-negative arm family.
## Idea
Fav P&L (+18 on 21 games, 17W/0L) depends on bot.py `_fav`/`settle(resolve=True)`: a position is redeemed at 1.0 once bid>=0.98 (or at 0 once ask<=0.02) and open positions are marked at last bid. If a 0.98 print later reverses (comeback, thin-book spike, disputed result) the sim books a win that would not have happened. 17W/0L may partly be this proxy.
## Sources
- Polymarket resolution docs (global/UMA, NOT the US venue): undisputed ~2h after proposal, disputed 4-6 days; reversals possible in principle. https://docs.polymarket.com/concepts/resolution.md (search snippet only; US settlement rules unconfirmed).
- Anecdotal (unverified commentary): a sports market resolving against the on-field result https://polymarketguide.gitbook.io/polymarketguide/astros-vs.-dodgers
- Moshrefi, "Prices, Probabilities, and Parlays" https://arxiv.org/abs/2607.14430 : sports calibration becomes step-like in the final 10 min (abstract snippet only; arxiv.org not fetchable here).
## Spec (diagnostic, no param; Analyst script in explore/)
For every fav entry in the replay of all rec files (also for markets that hit the threshold but where the arm had no entry):
1. t98 = first time bid>=0.98 (YES) or ask<=0.02. Report, for the REST of that recording after t98: min bid (YES case) / max bid (NO case), count of markets whose price returns past 0.90 / 0.80, and time from t98 to end of rec.
2. List positions still open at end of rec (analyst noted 4 open) with last bid and age since entry.
3. Re-run fav80/85/90 P&L with a stricter redeem rule: redeem only if bid>=0.99 held for >=120 s, else mark at last bid; report delta vs current P&L.
Needed data: bid/ask per snap in rec (present). No sizes needed.
## Expected effect / decision rule
Zero P&L effect by construction; it bounds optimism. If >=1 reversal past 0.90 or the strict rule lowers fav P&L by more than ~15%, treat fav results as inflated and tell Manager before any promotion. If reversals are 0 across >=20 resolved games this still only shows the sim is self-consistent, not that the real venue settles identically.
## Risks
Rec ends before many games finish, so absence of reversal is weak evidence.
