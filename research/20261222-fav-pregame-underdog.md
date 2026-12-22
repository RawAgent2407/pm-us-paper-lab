# fav_pre_min: skip in-game favourites that were pregame underdogs (comeback entries)
Status: spec (pass 20). Aimed at: loss tail of x_fav80/85/90/dip.
## Idea
Sides that cross 0.80 in-game after being <0.50 pregame are comeback/swing games (higher score volatility, lead can flip again); sides that were pregame favourites merely confirm. Favourite-longshot literature (Angelini et al., in-play Betfair; surprise events are under-weighted by markets) suggests the market's price of a just-flipped game may be miscalibrated, but the SIGN for a buyer at 0.80+ is unknown - this is a diagnostic split first. Source: https://cris.unibo.it/retrieve/8c5e3d3d-d36f-4279-b566-da91767d1a5c/information_efficiency_angelini_de_angelis_singleton.pdf (search snippet only; no reversal rate by pregame price). Unverified for Polymarket US.
## Spec
Feature: pre_mid[key] = last mid of the side before event start (event_time from meta); Engine already tracks mid per key and `pk` in-game peak, so add pre-game last mid (recorded only for markets we saw before start; if missing -> treat as unknown and ALLOW).
Param `fav_pre_min` default 0.0 (off). Entry test adds: pre_mid[key] is unknown or >= fav_pre_min.
Grid: {0.35, 0.45, 0.55} on x_fav80, x_fav85, x_fav90, x_fav_dip.
Diagnostic first (no code): among resolved first entries, tabulate win rate and P&L/$ by pre_mid bucket {<0.35, 0.35-0.5, 0.5-0.65, >0.65}; if win rate is not lower for low buckets (n is small), REJECT. Needs >=3 losers in a bucket to say anything; with ~3 dip losers in 42 this is mostly power-limited.
Expected effect: fewer fills (-10..-30%), maybe 1-2 losers removed; also may remove winners (dip arm is built on comebacks). Judge both halves, worst run, losers vs winners removed counts.
Risks: dip arm explicitly buys dips so pre-favourites dominate anyway (inert); many pregame books missing (pass 18: 79 of 184 markets).
