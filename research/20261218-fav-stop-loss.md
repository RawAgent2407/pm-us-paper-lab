# Fav mode: stop-out vs hold-to-resolution (mostly to rule out)
Priority 4 (ease: easy). Status: UNTESTED; expected near-null.
## Idea
Fav holds to the result. One upset at entry 0.85 costs -$5 and wipes ~5-6 wins. A stop that sells at the bid after a fall of X cents caps the upset loss, at the cost of a taker fee and of selling reversals that would have recovered. If in-game prices are near martingales, a stop changes variance, not expectation, and loses the fee, so this mainly tests whether tail risk can be cut cheaply.
## Sources
- Mechanism only. Win-martingale framing: "Win Martingales and the Delayed Halftime Principle" https://arxiv.org/pdf/2612.13313 (title only; not read). In-play momentum evidence is mixed (Ötting et al; Croxson & Reade; snippets). No Polymarket US evidence.
## Spec
fav_stop = 0.0 (off). Try {0.15, 0.25, 0.35}. Rule: after entry at price e on side key, each snap, if bid_of_key <= e - fav_stop then sell all via b.taker(key,"SELL_LONG", bid_of_key - sw_slip, qty) (full fee), mark done=True (no re-entry). For NO side bid_of_key = 1 - ask. Needs Engine to carry entry price in s.sw[n][slug] (it stores t and side; add entry).
Report: per-game P&L with/without stop, number of stops, how many stopped games recovered to win (regret count).
## Expected effect
Slightly negative mean (fee + regret), lower worst-game loss. Adopt only if the paired diff is >= 0 AND regret count is low; otherwise note as ruled out.
## Risks
Wide spreads in a collapsing book: stop fills at a worse bid than the trigger. Needs the 17W/0L sample to contain upsets; with 0 losses so far, replay can show only regret, not benefit. Wait for >=3 losing games.
