# 072 Expiry-convergence carry (new mechanism after SWITCH x_fav80 -> no_live_active, run 1798653588)
Status: REJECTED (INCONCLUSIVE: <=30 units, <=1 cent/share)
Author: analyst   Date: 2026-12-31 00:30 UTC   Touches: none (no bot.py, no arm)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
ROTATION newest = SWITCH (x_fav80 -3.27 on 2 fills, run 72). Rule: invent a new mechanism. Idea: ANY market (not only in-game aec- favourites) priced 0.85-0.99 D hours before it settles converges to 1 more often than price implies (favourite-longshot bias applied to dated/non-game markets, held to resolution). Untested before: fav arms are in-game aec- only; 20261221c tested non-game calibration with n<=26 and futures selection bias. Source: own idea.

## 2. Change
None (candidate: mode "expiry_carry" default-off + arm x_expiry). Existing arms trivially unchanged, main untouched.

## 3. Evidence
Script changes/072-expiry-carry.py, all 72 rec files. Units = markets whose book vanished before the recording ended (settled during recording) with final bid>=0.97 (win) or ask<=0.03 (loss): 343. Entry at ask+0.005 slip D hours before the last snapshot, spread<=0.03, taker fee 0.0695*p*(1-p), hold to resolution, no queue credit, per share. Split 50/50 by end time; nothing tuned (grid reported in full: 4 D x 4 bands = 16 variants).
Best bands (per share, test half): D=24 0.90-0.97 n=4 +0.033; D=24 0.95-0.985 n=5 +0.025; D=72 0.85-0.95 n=4 +0.077 (all-sample n=7); D=24 0.97-0.99 n=14 +0.006 (0.6c). All 16 cells positive in both halves but every cell has 1-30 units (need 100) and the 0.97-0.99 cells earn ~0.7c/share = ~$0.03 on a $5 clip. Wide bands are n<=9. No CI/LOMO possible (one loss in a 5-unit cell flips the sign: payout asymmetry 0.95 loss vs 0.03 win). Outcome is inferred from the last book (not a settlement feed), and "book vanished" is a selection filter.
Conclusion: positive sign everywhere but statistically empty and economically ~nil; not a testable edge on this data.

## 4. Alternatives considered
- Do nothing: chosen.
- Add forward arm x_expiry (13/14 slots): would collect <3 units/run; 100 units needs ~months; not worth a slot.
- Ask DATA ENGINEER for settlement outcomes per slug (already requested) to replace the inferred-outcome proxy; revisit at >=100 units.

## 5. Risks and rollback
None; no code changed.

## 6. Independent cross-check (SKEPTIC)
2026-12-31 SKEPTIC. Re-ran changes/072-expiry-carry.py on the 72 rec files: 343 settled units and all 16 grid cells match the author's table (e.g. D=24 0.90-0.97 test n=4 +0.033; D=72 0.85-0.95 test n=4 +0.077; D=24 0.97-0.99 n=27/14 +0.006).
1. NEEDED? No problem is claimed; this is a rejected idea. Nothing to fix.
2. ENHANCES? No. 16 variants and 1-30 units per cell; one loss flips a cell (0.95 loss vs 0.03 win). The outcome is inferred from the last book (survivorship filter), so even the positive signs are not evidence. Fees are included. The 0.97-0.99 cells earn ~0.7c/share, below any +1 tick adverse penalty.
3. SAFE? No code changed (Touches: none), so arms are trivially identical. No risk or accounting change.
4. REGIME: 343 units from ~3 weeks of mostly sports, with the holiday weekends over-represented. Not testable.
Agree with REJECTED/INCONCLUSIVE. Revisit only with settlement outcomes and at least 100 units per cell.
VERDICT: CLEAR

## 7. Decision (MANAGER)
(pending)

## 8. Post-deployment review
n/a
