# Live elapsed-time buy cutoff for market making (games decide late; stop buying in garbage/decision time)
Priority 3 (ease: easy). Status: UNTESTED. First elapsed-time test for the MM arms (fav-min-elapsed covers fav only).
## Idea
Information arrival (scores, injuries) is not uniform across a game; volatility and one-sided jumps rise as the game nears its end, and the informative moves come late while pricing is 40-60% until then. A maker that keeps bidding in the last phase meets the most adverse flow. Cut buys after X minutes of elapsed time, keep sell-only so inventory unwinds.
## Sources (unverified for Polymarket US)
- Win prob stays 40-60% until late; informative moves late: https://saltroad.substack.com/p/forget-taxes-lets-talk-about-football (blog)
- Late-game reversal base rates (so the late phase is NOT 'safe'): https://www.uvm.edu/~rsingle/JournalClub/papers/Gill-2000-TAS_LateGameReversals.pdf
- NBA margin sigma ~11.5-12 and noisy late margins (intentional fouls, garbage time): https://www.bettoredge.com/win-probability-calculator (vendor)
## Spec (Analyst)
- `live_stop_min` default 0 (off). Try {120, 150, 180} min after meta start; and `live_start_min` default 0 (try 15: skip first minutes of lineup/price discovery).
- Rule: BUY allowed only if live_start_min <= (now-ev)/60 <= live_stop_min when now>=ev and now-ev < 6h. Else sell-only.
- Step 1 (report-only, do first): active_only/base P&L, fills and markout by elapsed bucket {<30,30-90,90-150,150-210,>210 min}; if no bucket is clearly negative with n>=30 fills, stop (null).
- Data: b rows + trades + meta (have).
## Expected effect
Removes late-game jump losses; also removes the rest of the late winners. Judge paired on later run-half and ex-top-3. Null plausible.
## Risks
Sport durations differ (NFL ~3.3h, NBA ~2.5h, CFB ~3.5h): apply per sport prefix if buckets differ, only with >=15 games/sport (see fav-sport-split). meta start approximate.
