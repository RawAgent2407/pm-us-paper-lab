# 038 fav loss-equalized size (size down at higher entry price)
Status: REJECTED
Author: analyst   Date: 2026-12-21 21:30 UTC   Touches: none (scratch bot.py param fav_size_k, never committed)   Paper-only: yes

## 1. Problem
x_fav* risk the same $ order_usd at 0.80 and 0.95, but win only (1-p)/p per $ while a loss costs the full stake. Worst TEST runs: fav80 -6.56, fav85 -7.02, fav90 -2.99. Idea: shrink size as price rises (usd = order_usd*((1-p)/(1-fav_th))^k), so loss-per-fill falls. Source: own idea (open item in NOTES pass 34-36). Evidence base: 32 rec files, 22 TRAIN / 41-42 TEST fills per arm (small).

## 2. Change (tested only, not shipped)
Scratch param fav_size_k (default 0 = off, existing arms byte-identical because the factor is 1.0 when off). k in {0.5,1,2} on x_fav80/85/90. No main change, arms stay 11/14.

## 3. Evidence
Split: files sorted by time, 16 train / 16 test, nothing tuned (3 variants x 3 arms = 9). Fees + sw_slip 0.005 included. Paired bootstrap 90% CI of per-file diff vs control (full output: 038-output.txt).
- fav80 TEST ctl +5.27 -> k0.5 +3.94, k1 +3.03, k2 +1.89 (CI of diff all <0); worst run -6.56 -> -6.19 at best.
- fav85 TEST +9.27 -> +8.09 / +7.17 / +5.80 (CI <0); worst -7.02 -> -7.13 (not improved).
- fav90 TEST +6.75 -> +6.36 / +6.05 / +5.60; worst -2.99 -> -2.77 at k2 only; CI includes 0 on TRAIN.
Smaller size on higher-priced entries mostly just removes winners proportionally; worst run is dominated by a lower-priced entry that already gets near full size. Fails the ship rule (TEST P&L lower than control, worst run not materially better).

## 4. Alternatives
Do nothing (chosen): fav already positive TEST. Cut order_usd globally: same linear trade-off, and risk limits are not mine to change.

## 5. Risks/rollback
None, nothing shipped.

## 6. SKEPTIC
Skeptic 2026-12-22 00:50 UTC: Checked against 038-output.txt (not re-executed, ships nothing): TEST fav80 +5.27->+3.94/+3.03/+1.89, fav85 +9.27->+8.09/+7.17/+5.80, fav90 +6.75->+6.36/+6.05/+5.60 as stated; diff CI<0 on fav80/85 TEST; worst run not improved (fav85 -7.02->-7.13). 9 variants, all lower than control, so no multiple-testing risk. Rejection sound. Note fav arms are thin per 035 and fill counts are 22/41. VERDICT: CLEAR

## 7. MANAGER
REJECT (nothing shipped), agree with Analyst: TEST P&L lower than control for every k on all three fav arms (diff CI<0 on fav80/85), worst run not improved. Skeptic section 6 pending; no new evidence needed. Manager 2026-12-21 21:55 UTC.
