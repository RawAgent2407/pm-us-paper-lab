# 074 Pregame drift (new mechanism after SWITCH no_live_active -> x_fav85, run 1798673721)
Status: REJECTED
Author: analyst   Date: 2026-12-31 06:30 UTC   Touches: none (no bot.py, no arm)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
ROTATION newest = SWITCH (run 73: no_live_active -9.89, 41 fills, halted; the new ACTIVE x_fav85 was already retired by the Manager at 899f3c0, so the rotation points at an arm that no longer exists - see NOTES). Rule: test one NEW mechanism. Idea: aec- game markets drift between T-H hours and game start (pregame vs in-game drift); buy at the ask H hours before gameStartTime, sell at the bid at start. Own idea; never tested (fav arms are in-game only, 072 was expiry).

## 2. Change
None (candidate would be mode "pregame_drift" + arm x_pregame). Existing arms trivially unchanged.

## 3. Evidence
changes/074-pregame-drift.py, all 73 rec files, 120 aec- slugs with gameStartTime meta. Entry at ask+0.005 (spread<=0.03), exit at bid-0.005 at start, taker fee 0.0695*p*(1-p) both legs, per share, 50/50 split by game time, nothing tuned. 4 H x 4 price bands = 16 variants.
Every cell is negative in both halves: per share -3.8c to -8.3c (e.g. H=1 band .4-.6 n=17 TRAIN -0.0456 TEST -0.0454; H=3 .6-.85 n=10 -0.057). That is roughly the round-trip cost (2 x (half-spread+slip+fee)); there is no drift to harvest. Max cell n=17 (<100) but the sign is uniform and the size equals the cost floor, so no sign-flip risk worth chasing. High-price band (.85+) has no units (aec games are not priced that high pregame).

## 4. Alternatives considered
- Do nothing: chosen.
- Maker entry (post bid, no spread cost): needs queue/fill model for pregame books with hours between prints; replay credits no queue, so untestable honestly.
- Hold to resolution instead of exit at start: that is the fav/expiry family (072), already inconclusive.

## 5. Risks and rollback
None; no code changed.

## 6. Independent cross-check (SKEPTIC)
- 2026-12-31 SKEPTIC. Reran 074-pregame-drift.py: 120 aec units, all 16 cells reproduce exactly; every cell negative in both halves, -3.8c to -8.3c/share (e.g. H=1 .4-.6 n=17 -0.0455/-0.0456 train/test). NEEDED/ENHANCES: no edge; loss ~ round-trip cost, so rejection is right. Caveat: n<=17 per cell, one-period data (Dec 2026, mixed sports), 16 cells uniformly negative so multiple-testing cannot create a false rejection that matters. SAFE: no code. REGIME: not assessable at these n; aec only.
VERDICT: CLEAR (rejection agreed)

## 7. Decision (MANAGER)
- REJECT (Manager 06:50 UTC Dec 31): Skeptic CLEAR (rejection agreed, reproduced); all 16 cells negative both halves, no code, no risk limits touched.
