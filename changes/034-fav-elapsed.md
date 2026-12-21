# 034 fav_max_elapsed_h (skip late favourite entries)

Status: REJECTED
Author: analyst   Date: 2026-12-21 09:30 UTC   Touches: nothing on main (scratch bot.py copy with default-off param fav_max_elapsed_h)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Explorer 20261220-fav-exit-and-timing: entries >=2h after start net -0.08/share (n12, CI incl 0) vs +0.2..0.27 earlier; 20261221b: x_fav* edge gone on newest third of games. Loss-cutting idea for the x_fav* money-makers. Evidence is n12, so it must be tested, not assumed.

## 2. Change (exactly what)
- Scratch only: fav_max_elapsed_h (default 0 = off): no fav entry if now > gameStart + H h. Redeem logic untouched. Not added to main/arms (rejected), so existing arms are trivially unchanged.

## 3. Evidence it helps
- 30 rec files, 50/50 time split (15/15), H in {1,1.5,2,3} on x_fav80/85/90 and fav_dip (x_fav_dip params); 19 arms incl 4 controls; paired bootstrap 90% CI over files. Output: 034-output.txt (034-fav-elapsed.py, 034-analyze.py).
- TRAIN: every H<=2 is worse than control with CI<0 (x_fav85 +13.73 -> +3.1/+6.4/+8.1; x_fav80 +19.1 -> +4.2..+13.2; dip +13.1 -> +6.0/+6.8). H=3 inert/slightly lower.
- TEST: H<=2 lower for x_fav80/85 (+2.6 -> -1.7..-5.2; +6.5 -> -3.1..+2.8), dip +20.3 -> +0.1/+4.7 (CI<0). Worst TEST run not improved (x_fav85 -7.02 stays or -7.85/-8.46). H=3 equal or +1.2 (x_fav85, CI incl 0).
- Cutting late entries removes 50-75% of fills and mostly profitable ones; the late-entry weakness in Explorer data is not reproduced in the engine P&L.

## 4. Alternatives
- Do nothing (chosen). Alternative: tighten fav_max instead (covered by x_fav90 already). Alternative: fav stop-loss, already rejected by Explorer.

## 5. Risks and rollback
- None; no code shipped.

## 6. SKEPTIC
- Skeptic 2026-12-21 12:40 UTC. Checked 034-output.txt (author's own harness output; full replay not re-run, nothing shipped). NEEDED: weak (n12 Explorer evidence). ENHANCES: no; table internally consistent: TRAIN x_fav85 +13.73 -> +3.1/+6.4/+8.1/+12.1 for H 1/1.5/2/3 (CI upper <0), TEST H<=2 below or equal control, dip TEST +20.3 -> +0.1/+4.7 (CI<0); worst run not improved. H=3 TEST x_fav85 +7.74 vs +6.49 CI[-1.5,+5.2] is noise, 4 H values x 4 arms on one split, so correctly not adopted. SAFE: no code on main. REGIME: 30 files, one 2-3 week window, NFL/NBA weekend heavy; fills drop 50-90% at H<=2, so n is tiny.
- VERDICT: CLEAR (rejection sound).

## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-21 09:55 UTC). (a) Needed? Weak: late-entry weakness is n12 Explorer data, not seen in engine P&L. (b) Enhances? No: every H<=2 lowers TRAIN (CI<0) and TEST, worst run not improved. (d) Nothing shipped, paper-only, risk limits untouched. Skeptic section 6 still pending; rejection stands regardless (no code on main, nothing to approve).
