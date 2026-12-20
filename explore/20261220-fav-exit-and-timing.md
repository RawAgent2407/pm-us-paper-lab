# Favourite entries: stop-loss exits, entry delay, time-in-game (2026-12-20 08:40 pass, 25 rec files = NO new data since 00:40 pass)
Script: explore/20261220-fav-exit-and-timing.py (stdlib). Same setup as 20261220-calibration.md: 42 resolved aec markets (outcomes inferred from final book), first-passage entry into band, live only (t>=meta start), +1c slippage, taker fee 0.0695p(1-p) on entry (and on exit when stopped), unit = market, train oldest 60% / test newest 40%, bootstrap 90% CI over markets.
## 1. Stop-loss on favourite (sell at bid when bid <= entry - X) -> REJECTED
Band 0.70-0.90 (36 games): hold +0.163 [.11,.21] (test +0.137). Stop 0.10: -0.027; 0.15: +0.004; 0.20: +0.031; 0.30: +0.042 (test +.078, CI incl 0). Band 0.80-0.90: every stop level negative (-0.01..-0.03; test -0.05..-0.07). Reason: intragame dips mean-revert / favourites still win ~86%; stopping pays spread+2 fees and sells winners. Do NOT add stop-loss to x_fav*; hold-to-redeem stays.
## 2. Entry delay (confirm price still in band after N s) -> no gain
60 s: +0.157 (n=24, fewer units, same mean); 300 s: +0.101 (test +0.078, CI incl 0). Waiting only loses edge. No spec.
## 3. Time-in-game (hours since meta start), band 0.70-0.90, +1c
<0.5h +0.217 (n10), 0.5-1h +0.274 (n8), 1-1.5h +0.210 (n3), 1.5-2h +0.262 (n5), **>=2h -0.076 [-.25,+.09] (n12; train -.165, test -.013)**. Band 0.80-0.90 only: >=2h +0.061 (CI incl 0) vs +0.13..+0.18 earlier. The weak slice is late entries (long games / game end near, little time for favourite to be repriced, also start-time metadata may be imprecise). Early/mid entries are uniformly +0.2..+0.27 but mostly n<10 per cell.
Verdict: PROMISING-BUT-UNPROVEN filter, CI of the removed slice includes 0, 12 units, one time-split with n=7 test. Hold-all remains the base case; this is a candidate slice to re-test on fresh games, not a ship item.
## Spec for ANALYST (optional, default OFF, paper only)
- Param `fav_max_elapsed_h` (default None=off). Rule: in x_fav* arms skip a new entry if (now - game meta start) > fav_max_elapsed_h hours; run as ONE extra paper arm `x_fav70_early` (fav_th 0.70, fav_max_elapsed_h 2.0) beside x_fav80/x_fav70. Log entry elapsed-hours per game. Judge only on fresh games (post 2026-12-20): adopt only if >=25 fresh games and the >=2h slice (counterfactual, logged) has mean net < early slice with CI90 of the difference excluding 0.
- No stop-loss, no entry delay.
## Honesty notes
All results share the 42 games of the calibration pass (not independent evidence), fills assumed at displayed ask with no size, outcomes inferred. Not a new profit claim.
