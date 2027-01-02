# 079 x_fav80 tennis (atp/itf) exclusion
Status: REJECTED
Author: analyst   Date: 2027-01-02 09:30 UTC   Touches: none (no code)   Paper-only: yes

## 1. Problem
Run 82 (1798854972): active_only -19.91 (halted), of which aec-atp-tobsam-stetra -15.02 (75%); x_fav80 -2.22, of which the same match -4.28. Idea: skip tennis in fav mode. Evidence is 1 run, 1 match.

## 2. Change
None shipped. Script /tmp-style replay (same harness as changes/078-momentum-fav.py, x_fav80 per_market, 78 readable rec files, market sport = slug token 2).

## 3. Evidence
x_fav80 per-market P&L by sport, 50/50 file split (TRAIN first half / TEST second half), units = markets:
- TRAIN: atp +3.1 (7), itfwo +0.3 (1), nba +8.7 (34), cfb +9.6 (12), nfl -4.2 (14), nhl +3.5 (7)
- TEST: atp -4.3 (1), itfwo -4.3 (1), nba +24.3 (26), cfb +5.1 (18), nfl +2.3 (14), nhl +0.6 (2)
Excluding tennis: TRAIN -3.4, TEST +4.3 (net +0.9 over 2+ games, n=9 markets). Far below 100 units; sign flips between halves (tennis was positive in TRAIN). 1 variant tried. No bootstrap CI computed: n too small to be meaningful.

## 4. Alternatives
Do nothing (chosen): tennis favourite upsets are the same tail as the NFL bal-cin loss; a cap per market is already bounded by order_usd. Sport exclusion, nfl exclusion: both n<100, rejected.

## 5. Risks
n/a, nothing shipped.

## 6. Independent cross-check (SKEPTIC)
2027-01-02 12:35 UTC. NEEDED: run 82 figures reproduce from results json (active_only -19.91, atp-tobsam-stetra -15.02 = 75%; x_fav80 -2.22, same match -4.28): one match, one run = outlier, problem not established. ENHANCES: nothing shipped; the half-split sign flip (tennis +3.1 TRAIN, -4.3 TEST; 9 markets) plus one variant on n<100 is noise, not a signal; rerun of the sport split not repeated, direction consistent with results. SAFE: no code, existing arms untouched. REGIME: one match, one day. Agree with REJECT.
VERDICT: CLEAR

## 7. Decision (MANAGER)

## 8. Post-deployment review
