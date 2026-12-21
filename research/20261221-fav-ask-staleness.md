# x_fav entry only when the ask is backed by a recent print (loss cut for x_fav)
Pass 17. Status: NEW, testable now on rec/ (b rows + t rows). Different from fav-entry-confirm (time-above-threshold) and last-trade-recency (rejected on champion/x_fav as an AGE gate).
## Idea
x_fav buys when ask+slip lands in [fav_th, fav_max]. A thin book can show a transient ask above fav_th with the last print still lower (blip) or ask far above the last print (we overpay). Gate on PRICE agreement, not age: require last_trade_price >= fav_th - fav_conf_tol, i.e. the market has actually traded at the level, and ask - last_trade <= fav_ask_gap.
## Sources
none external; microstructure logic. Stale-quote / quote-vs-trade disagreement discussed generally in Glosten-Harris style adverse-selection papers (unverified for Polymarket US).
## Risks
Reduces fills; extreme-price winners may be exactly those where prints lag. Pass-14/15 style rejections (floors, max_open, take) suggest null. Judge worst game and paired CI, not total.
## Spec
- Params (default off): fav_conf_tol=None (off), fav_ask_gap=None. Rule in Engine._fav: need s.last_px[slug] (last print price, side-adjusted for #NO = 1-p); skip entry if last_px < fav_th - fav_conf_tol or ask - last_px > fav_ask_gap. Try fav_conf_tol in {0.01,0.03,0.05} x fav_ask_gap in {0.01,0.02}; skip (do not retry later) means the entry may fire on a later snap (one-entry-per-game stays).
- Diagnostic first: for every x_fav85 entry compute gap = ask - last print and its win/loss; if all 3 losing games have gap <= median gap, stop.
- Needs: trade prints per slug (rec t rows), already replayed. Expected: small; maybe avoids 1 of ~10 losers. REJECT if TEST P&L drops in both halves.
