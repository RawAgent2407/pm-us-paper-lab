# Fav mode: confirm the threshold cross (persistence, spread cap) before the taker buy
Priority 2 (ease: easy-medium). Status: UNTESTED hypothesis.
## Idea
`_fav` buys the first snap where ask+slip (or 1-bid+slip) lies in [fav_th, fav_max]. One thin-book ask spike or a wide spread triggers the single per-game entry at a bad price, and the arm only gets one entry per game. Requiring the cross to persist and the spread to be tight avoids paying for transient quotes. This is a price-quality filter, not an alpha claim.
## Sources
- Mechanism only: Bartlett & O'Hara (Kalshi adverse selection) https://conference.nber.org/conf_papers/f243677.pdf (snippet, via earlier passes).
- Thesis on Polymarket NBA in-game markets: only 7 executable single-market anomalies, median 3.6 s (secondary snippet, unverified): quote spikes that vanish in seconds exist, so a 30-60 s persistence test is longer than typical noise. https://escholarship.org/content/qt67x6v3qd/qt67x6v3qd.pdf
- No source tests this on Polymarket US. Pure engineering hypothesis.
## Spec
New BASE params (defaults = current behaviour):
- fav_confirm_s = 0 (off). Try {15, 45, 120}. Rule: candidate side must satisfy fav_th <= price <= fav_max on every snap for the last fav_confirm_s seconds (keep per-slug timestamp of first continuous satisfaction; reset when it fails); buy on the first snap after the window elapsed, still at the CURRENT ask+slip.
- fav_max_spread = 1.0 (off). Try {0.04, 0.02}. Rule: skip when ask-bid > fav_max_spread (for NO: same spread).
- Optional fav_trade_confirm = False: also require last real trade price for that side >= fav_th - 0.02.
Data: snaps and trades already in rec. Run as paired comparison on identical games vs x_fav80 (and x_fav85).
## Expected effect
Fewer entries (some games skipped as price moves on), entry price lower by ~0-1c when it works. Win rate unchanged if the trigger carries no extra information; then the gain is only cost saved. Judge: paired per-game diff and mean entry price, NOT total P&L (fewer games).
## Risks
Price keeps rising during the wait (buy later at higher price, fewer wins priced in); tiny n (21 games). Treat as inconclusive until >=100 games.
