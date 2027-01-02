# 080 Pregame-anchor favorite filter (x_fav80 variants)
Status: REJECTED (no code shipped; bot.py/arms.json untouched, arms 6/14)
Author: analyst pass 132   Date: 2027-01-02 15:20 UTC   Touches: none (offline subclass, changes/080-pregame-anchor-fav.py)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Trigger: ROTATION SWITCH -> no_live (run 83, x_fav80 -4.78 on 1 fill). x_fav80 is the only positive non-active_only arm (pooled +20.99) but loses on upsets. New mechanism: anchor on the PRE-START mid. Does a team that was already the pregame favourite (favourite stays favourite) beat one that was a pregame underdog who came back (comeback favourite)? Not in changes/001-079.
- Evidence scale: x_fav80 = 139 fills over 81 files (TRAIN 76, TEST 63) but only ~30-35 of them have a pregame snapshot at all (recordings often start after kickoff) => far < 100 units.

## 2. Change (exactly what)
- Offline only: Engine subclass records last mid before meta start time; _fav allows only the side whose pregame anchor is in [anc_lo, anc_hi]. No production code. Existing arms untouched (nothing to compare).

## 3. Evidence it helps
- 81 readable files (1797504921 truncated, skipped), time order, TRAIN = first 40, TEST = last 41. 4 variants (multiple-testing: 4), same fav_th 0.8 as x_fav80, taker fee + 0.005 slip (engine default), no queue credit.
| arm | TRAIN pnl/fills/worst | TEST pnl/fills/worst |
|---|---|---|
| x_fav80 | +21.33 / 76 / -6.56 | +18.78 / 63 / -5.07 |
| anchor>=0.5 (pregame fav) | +11.34 / 22 / -3.89 | +10.23 / 21 / -4.45 |
| anchor>=0.6 | +2.16 / 14 / -4.07 | +10.05 / 14 / -1.68 |
| anchor<=0.5 (comeback) | +0.84 / 8 / -2.76 | -5.95 / 8 / -5.07 |
| anchor<=0.4 | +3.61 / 5 / -0.91 | -4.48 / 3 / -5.07 |
- Filtered arms give up most of x_fav80's P&L (TEST +10 vs +18.8) because they drop entries with no pregame anchor; worst TEST run is not better for >=0.5 (-4.45 vs -5.07 marginal, n 21). Comeback favourites lose in TEST (-5.95 on 8 fills, one upset) but train positive: sign flips, n 3-8. No bootstrap run: ship bar (TEST>x_fav80 and n>=100) is not met by any arm.
## 4. Alternatives
- Do nothing (chosen): x_fav80 unchanged. Skip comeback favourites: n=8-11 units, sign unstable. Leave-one-market-out not run (fails gate).
## 5. Risks and rollback: none, nothing shipped.
## 6. SKEPTIC (2027-01-02 18:35 UTC)
1. NEEDED? One x_fav80 fill loss (-4.78) is the trigger; noise. 2. ENHANCES? Not rerun (author's own gate fails: no variant beats x_fav80 TEST, 4 variants vs one split, ~21-22 units with an anchor, far below 100). Comeback sign flip (+0.84 -> -5.95) is n=8. 3. SAFE: nothing shipped, offline subclass. 4. REGIME: only ~30-35 fills have a pregame snapshot; NFL/CFB heavy. Agree with REJECT.
VERDICT: CLEAR
## 7. MANAGER DECISION (2027-01-02 15:55 UTC): REJECT. Not needed enough (1 fill loss), no enhancement: filtered arms give up ~half the TEST P&L, worst run not clearly better, <100 units (~30-35 with anchor). Paper-only, no limits touched.
## 8. POST-DEPLOYMENT: n/a (nothing shipped).
