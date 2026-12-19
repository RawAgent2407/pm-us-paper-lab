# Live-only price band: do not quote buys on decided/near-decided live games
Priority 2 (ease: easy, arms/params + 3 lines). Status: UNTESTED. Differs from favourite-band (20261214, global min_bid/max_bid) because it applies ONLY after the event start, where repricing is a jump process.
## Idea
Pregame, a 0.10 or 0.90 quote is a slow-moving long shot/favourite. In a live game, a bid at 0.85 means the game is nearly decided and the remaining move is a jump to 1 (small gain) or a collapse (big loss) - the asymmetry the favourite-longshot literature and late-game reversals data describe; a bid at 0.10-0.20 means the team is losing and further news is one-sided. Mid-band (0.30-0.70) live quotes are where two-sided flow exists. Restrict live buys to the mid band and see whether the worst live markets (aimrc/atp/cfb-kenest losses) disappear without losing the gs-tor/lal-min style winners.
## Sources (unverified for Polymarket US)
- Late-game leads convert at ~83% (3rd-quarter NBA leader) and in-game NFL probabilities are slightly conservative (70->72%, 90->93%): https://www.uvm.edu/~rsingle/JournalClub/papers/Gill-2000-TAS_LateGameReversals.pdf , https://saltroad.substack.com/p/forget-taxes-lets-talk-about-football (blog-grade). Implication: high-priced live favourites are not overpriced, so a MAKER buying them has no edge but carries jump risk; supports abstaining, not shorting.
- Step-like calibration in the last 10 min of sports markets (already cited in pass 8): arXiv 2607.14430.
## Spec (Analyst)
- `live_min_bid` default 0.0, `live_max_bid` default 1.0 (off). Try (0.25,0.75), (0.30,0.70), (0.20,0.80).
- Rule: if meta event time ev exists and now >= ev (live): require live_min_bid <= s.bid <= live_max_bid for BUY; sell-only otherwise. Non-live markets keep min_bid/max_bid.
- Report per arm: pooled P&L, live-market P&L vs non-live (controls should be identical), worst market, ex-top-3, run halves.
- Data: b rows + meta (have).
## Expected effect
Cuts live tail losses at the price extremes; costs the fills at the extremes (low-fee, high-volume). Sign unknown; null plausible.
## Risks
meta start = min(gameStartTime,endDate) (approximate); long-dated 'event time' markets must not be treated as live (use live_max_age_hours semantics: only if now-ev < 6h).
