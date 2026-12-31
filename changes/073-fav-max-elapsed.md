# 073 fav_max_elapsed_h (skip fav entries once game >= 2h old)

Status: REJECTED
Author: analyst   Date: 2026-12-31 03:25 UTC   Touches: none shipped (bot.py change tested then reverted; arms.json untouched)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Source: explore/20261231-fav-rerun25.md: fav entries with game elapsed >=2h were negative in both halves (train n25 ~-0.10/sh, test n14 ~-0.07/sh) but pooled CI incl 0. Loss-cutting idea for x_fav*.
- Replay on all 72 rec files (71 readable), per-file fresh engine: x_fav80 TOTAL +47.3 (TRAIN +22.7, TEST +24.6, 49 test fills). Elapsed>=2h entries are the only suspected leak; evidence 39 games (<100 units).

## 2. Change (exactly what)
- Tested default-off `fav_max_elapsed_h` (skip _fav entry if now-gameStart >= h*3600) in bot.py, arms t_f80_e2 / t_f80_e1.5 / t_f70_e2 (temp arms file only).
- Existing 7 arms: replay per-file pnl AND fills old bot.py vs new bot.py: 0 diffs over 71 files. Change NOT shipped (reverted; no arm).

## 3. Evidence it helps
- Split 50/50 by file order (35/36); no tuning on test. Variants tried: 4 (h=2, 1.5 on th .80; h=2 on th .70).
| arm | TRAIN | TEST | test fills | worst TEST file |
| x_fav80 | +22.71 | +24.55 | 49 | -4.35 |
| f80 e2 | +16.32 | +25.20 | 31 | -1.68 |
| f80 e1.5 | +7.13 | +14.42 | 20 | -1.68 |
| f70 | +29.86 | +37.24 | 49 | -5.10 |
| f70 e2 | +33.55 | +35.05 | 37 | -3.11 |
- Paired (file-level bootstrap 90%): f80 e2 - fav80: TRAIN -6.4 [-17.6,+5.4], TEST +0.66 [-13.2,+16.6]. f70 e2 - f70: TRAIN +3.7 [-11.0,+19.4], TEST -2.2 [-14.4,+12.2]. All CIs include 0, signs inconsistent across halves. Filter removes volume, not edge. LOMO/+1 tick not run (nothing to defend).
- Side note: f70 TEST +37.2 vs f80 +24.6 but worst test file -5.10 vs -4.35 (fails "no worse" gate); th .70 is a param tweak of x_fav80, not shipped.

## 4. Alternatives considered
- Do nothing (chosen): fav80 is positive both halves with costs.
- Stricter h=1.5: halves TEST P&L (+14.4). Rejected.

## 5. Risks and rollback
- Nothing shipped; no rollback.

## 6. Independent cross-check (SKEPTIC)
- 2026-12-31 SKEPTIC. NEEDED: no; 39 games, test fills 49, author's own CIs include 0 with sign flips across halves. ENHANCES: no; f80_e2 paired TRAIN -6.4/TEST +0.66, 4 variants vs one split. Agree: filter removes volume, not edge. SAFE: nothing shipped, bot.py reverted, arms untouched (0 diffs claimed; no commit on main to replay). I did not rerun the temp-arm replay (script not committed); I rely on the author's table, which is internally consistent. REGIME: x_fav80 pnl comes from ~2 fills/run on a few game days; thin. Side note: f70 is a param tweak, not evidence.
VERDICT: CLEAR (rejection agreed; nothing to promote)

## 7. Decision (MANAGER)
- REJECT (Manager 03:55 UTC Dec 31): problem unproven (<100 units, CIs include 0), no enhancement shown, nothing shipped, no risk limits touched. Skeptic section 6 pending; rejection stands regardless.

## 8. Post-deployment review
- n/a
