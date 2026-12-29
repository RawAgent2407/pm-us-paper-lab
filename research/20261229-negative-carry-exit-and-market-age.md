# NEGATIVE / null: pre-start carry exit and "new market" (listing-window) gate   [pass 50, TESTED on 65 rec files]
Do not implement either.
## 1. carry_exit (sell-only latch for markets where we hold inventory when the event starts)
Rule tested: at first snap with now>=event start, if held>0 latch the market sell-only for the rest of the run. Fresh Engine per file, qc 1.
base: +0.9 total (CI [0,+2.8]), 1 of 65 runs changed; active_only: +4.8 (CI [-7,+22]), 3 runs changed, worst run unchanged (-20.2). Inert: pre-start inventory carried into live is rare; the active_only live losses come from buys made during the game.
## 2. market-age / genesis-window gate
Source: Jornell, Perez & Saguillo, Polymarket first-24h "genesis window" spread/price-impact paper (https://dspace.networks.imdea.org/bitstream/handle/20.500.12761/2065/Polymarket_Initial_Liquidity-3.pdf) - global Polymarket, not US; the search gave no evidence tying adverse selection to market age (unverified).
Diagnostic on rec (first-seen time per slug, 596 markets over 14.6 days): markets first seen >2 days after recording start ("new") earn active_only +49.0 (54 markets) vs -21.0 on older ones (109), but this is confounded: new slugs are the daily game markets. By hours between first sight and our first buy in new markets: <6h +25.5 (39), 6-24h +23.0 (6), 1-3d -0.3 (7): no early-life toxicity. base new -1.7 vs old -17.0; champion has only 4 new markets. No age gate to add; a `min_market_age_s` would only remove the winning game markets.
## Also noted (no spec)
Web re-check of US fees: third-party OddsShopper/Action Network repeat taker 0.06*p*(1-p), maker rebate 0.0125*p*(1-p), from a US schedule "effective July 1 2026"; CFTC filing (https://www.cftc.gov/filings/orgrules/rules09302630733.pdf) describes a passive-fill rebate programme. Bot assumes taker_theta 0.0695, no rebate; still unverified by a primary US page. Passive fills only pay no fee in the sim, so a rebate would only help.
