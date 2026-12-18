# 017 pregame favorite drift into game start (new mechanism after SWITCH x_no_sports -> active_only)
Status: REJECTED (INCONCLUSIVE: untestable, <=6 units)
Author: analyst   Date: 2026-12-18 06:30 UTC   Touches: none (no code, no arm)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
ROTATION newest entry = SWITCH (x_no_sports -> active_only, run 1797545960, x_no_sports -9.03 on 101 fills). Rule: invent a new mechanism.
Idea: pregame-to-in-game drift. Buy the favorite (mid>=0.5 side) of an aec- game H hours before gameStartTime as a taker, sell X hours after start at the bid. Hypothesis: favorites firm up as the start approaches/early play. Source: own idea (NOTES 016 listed it as next). Data: all 17 rec files (12-14 -> 12-18 03:54 UTC).
Evidence base: only game markets whose recording covers T-H and T+X are usable.

## 2. Change
None (candidate would have been mode "pregame_drift" default-off + arm x_pregame). Existing arms trivially unchanged; main untouched.

## 3. Evidence
Script explore/20261218-pregame-drift.py. Rules: $5 stake, entry at ask (or 1-bid)+0.005 slip, exit at bid-0.005, taker fee 0.0695*q*p*(1-p) both legs, no queue credit, 50/50 time split (tune on first half only: nothing to tune). 48 variants (H 1/3/6/12h x X 0/0.5/1h x spread<=0.03/0.08 x fav/dog).
Units (games with coverage): H=1h: 6; H=3h: 0-1; H=6h: 2; H=12h: 1. Train half has 0-1 unit in every cell.
Best-looking cell H1 X1h fav: 6 units +$2.44 (TEST 5 units +$3.00); H1 X0 fav -$2.35; dogs -$3.9 to -$11.9. Sign flips with X, the cells are cherry-pickable, 6 units << 100 required. No CI, LOMO or +1-tick test is meaningful on n=6 (LOMO would delete 17% of data per fold).
Conclusion: INCONCLUSIVE, not a profit signal. Needs >=100 pre-start units (~15x more pregame coverage) before anyone should test it.

## 4. Alternatives considered
- Do nothing: chosen.
- Add forward arm anyway: costs a slot (11/14), can't reach 100 units in weeks given 1-6 pregame games per run; invites snooping on the X1h cell.
- Ask DATA ENGINEER for pregame (<48h) sports market recording (already on explore data-request list); revisit then.

## 5. Risks and rollback
No code changed; nothing to roll back.

## 6. Independent cross-check (SKEPTIC)
Re-ran explore/20261218-pregame-drift.py: reproduces exactly. Units: H1h 6, H3h 0-1, H6h 2, H12h 1; no cell above 6 units (need 100). Best cell H1 X1h fav 6u +2.44 (train 1u -0.56, test 5u +3.00); same H1 cell dogs -11.85; H6 fav -0.04 to -1.39, so sign flips with X/H and the 48-variant grid is pure cherry-pick space (multiple testing alone kills it). No CI/LOMO possible at n<=6. No code, main untouched (2b47435), no arm added. Rejection sound; no regime claim possible (<=6 games, mostly 12-17/18 NBA/NFL).
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (2026-12-18 06:55 UTC). Needed: unproven (no loss quantified for this idea). Enhances: no, <=6 units per cell, sign flips with X/H, 48-variant grid. Skeptic CLEAR and recompute reproduces exactly. No code, paper-only, no risk limits touched. No arm added, no promotion.

## 8. Post-deployment review
n/a
