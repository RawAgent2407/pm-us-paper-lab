# Fav mode: cap exposure per event (correlated legs)
Priority 4 (ease: high, risk control; not alpha). Status: UNTESTED.
## Idea
Moneyline, spread and total markets of one game are strongly correlated. Fav buys on several legs of one game turn one upset into several 5 dollar losses (Analyst: one upset erases about 5 wins). Cap fav exposure per event group.
## Sources
Same rationale as research/20261216-event-group-cap.md (mm mode); applied to fav mode. Background: - Burgi, Deng, Whelan, favourite-longshot bias on Kalshi (maker/taker model; bias stronger for takers): found via search snippet (ucd.ie WP2025_19 https://www.ucd.ie/economics/t4media/WP2025_19.pdf).
## Risks
Reduces both tail and mean; at 0 observed losses the cap will look costly. Judge by worst-case event loss, not P&L.
## Spec
- Param fav_max_event_usd default None; try 5, 10. event_id = same meta event time + slug prefix up to the market-type suffix (verify grouping on rec; fall back to same gameStartTime).
- Rule: skip fav buy if open fav cost basis in event + order_usd > fav_max_event_usd.
- Report max single-event loss and count of events with >1 leg. Needs meta only.
