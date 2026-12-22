# 045 deeper bid-depth (0.05) as forward arm x_depth05

Status: IMPLEMENTED (forward-test arm only; no promotion)
Author: analyst pass 45   Date: 2026-12-22 18:35 UTC   Touches: arms.json (+x_depth05); bot.py UNCHANGED (bid_depth param exists since 043)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Base mm arm pooled -255 over 36 rec files, worst single run -30.5; 043 (x_depth03) fixed most of it but its edge under a 1-adverse-tick penalty is thin (TRAIN -16.6, ex-top3 TEST/pooled -26.7). Deeper bids fill only on strict-through prints, where missing queue credit matters least (fewer phantom fills).
- Source: research/20261222-deep-bid-depth-005.md (pass 23 #2). Pre-set pass criteria from that spec: TEST>0, every third>=0, paired CI90>0, ex-top-3 positive, worst run no worse than -8.

## 2. Change
- arms.json: x_depth05 = {bid_depth: 0.05} on base limits. No code change: existing arms cannot change (bot.py untouched; arms.json only appends an arm, and arms are independent Paper instances).
- Script changes/045-depth-deep.py (= 043 script, base only, depth 0.03..0.10), outputs 045-output.txt, 045-robust-output.txt.

## 3. Evidence it helps
- 36 files, 50/50 by file time (18/18); fill models as 043: sim, thru (strictly through only), thru_pen (+0.01 adverse on buy fills); halting 30s tick. 6 depths x 4 models = 24 cells, one arm family. d05 picked as best TRAIN among depths 0.03-0.07 under thru_pen (+12.2), not on TEST.
- base control halting TRAIN -86.8 / TEST -168.3 (worst -30.5).
- base_d05 sim halting: TRAIN +26.9, TEST +129.7 (paired d +298.1 [+156.6,+466.6]), fills 365/626, worst run -5.79.
- thru_pen (1 tick adverse): TRAIN +12.2 (d +99.0 [+51.9,+143.8]), TEST +63.0 (d +231.3 [+138.5,+359.4]), worst -7.73. Thirds abs +15.5/+45.5/+14.2 (all >0; diff vs base +88/+130/+113).
- Ex-top-3 markets (thru_pen, 96 units): total +75.2 -> +21.4 still positive (d03: -26.7, d04: -1.8, so d05 is the shallowest depth surviving this). Units 53 pos / 43 neg.
- Worst-run: base -30.5 -> -5.8 (sim) / -7.7 (penalty), meets <= 8.
- Weakness: ~1000 fills over 36 files; no queue model; one ~4-week window; top-3 markets give 72% of penalty P&L. Selection: grid widened after seeing d03.

## 4. Alternatives considered
- Do nothing: keep x_depth03 only (thinner under penalty, fails ex-top3).
- x_depth07/d10: higher penalty P&L (+76/+102 TEST) but 137/49 fills: too few to judge forward; revisit if d05 forward confirms.
- Depth on champion/ao: closed by 043.

## 5. Risks and rollback
- Queue optimism at depth, knife-catching on score shocks. Detect: forward P&L << replay (expect ~+0.9/file sim penalty). Revert: delete x_depth05 from arms.json. Arms 12/14.

## 6. Independent cross-check (SKEPTIC)
- (pending) re-run changes/045-depth-deep.py with main bot.py.

## 7. Decision (MANAGER)
- (pending)

## 8. Post-deployment review
- (pending) after >=100 forward fills.
