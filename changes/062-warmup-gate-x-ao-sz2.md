# 062 warm-up gate (warm_s=600) on x_ao_sz2
Status: REJECTED
Author: analyst   Date: 2026-12-26 UTC   Touches: none on main (prototype bot.py `warm_s` + arm x_ao_sz2_w600 tested and reverted)   Paper-only: yes

## 1. Problem
- Source: research pass 35 #1. x_ao_sz2 worst run -13.5 (51 files); loss tail at run start suspected. Need: cut worst-run loss without losing P&L. x_ao_sz2 total +311 on 51 runs (TRAIN +103.5, TEST +207.8), but 3 runs dominate (research pass 33), so a tail cut is the only defensible lever.

## 2. Change (prototype, NOT shipped)
- Default-off `warm_s`: no BUY until market observed >= warm_s s in the run (engine `first_seen`). Arm x_ao_sz2_w600 = x_ao_sz2 + warm_s 600.
- Existing arms byte-identical: per-arm per-file P&L for all 9 arms x 51 files equal before/after (checked, identical=True). e.g. champion total +185.64, active_only +148.95 both unchanged.

## 3. Evidence
- Split 50/50 by file order (26/25), one variant chosen from the researcher's 3 (120/600/1800) = 3 variants tried on the same files; none tuned by me.
- Plain engine replay (no queue haircut), 51 files: TRAIN 103.5 -> 120.5, TEST 207.8 -> 211.8, worst TEST -13.46 -> -9.58 (fees incl.).
- TEST paired diff +4.0 per 25 runs, 90% bootstrap CI [-2.5, +11.9] (spans 0). Units: files.
- Per file: 7 better, 17 worse, 27 same. Top-1 file = +21.9; excluding top-3 files diff = -6.9. => gain is one run; worst-run cut is real but small (~4).
- Researcher's own replay: warm 120 hurts TEST (207.8 -> 143.7), 1800 hurts TRAIN; non-monotonic = noise-like.
- Not done: LOMO, +1 tick adverse (not needed to decide; main criterion already fails).

## 4. Alternatives
- Do nothing (chosen): x_ao_sz2 already cuts the thin long-dated tails; gain here is not distinguishable from zero.
- warm 1800: TRAIN falls (103.5 -> 79.4), rejected.
- Live relevance: paper runs restart every ~335 min, so a run-start gate is a repeated cost; but if the live bot runs continuously it is inert.

## 5. Risks and rollback
- None; nothing merged (main bot.py/arms.json reverted, arms 9/14).

## 6. Independent cross-check (SKEPTIC)
2026-12-26 06:50 UTC. Script unsaved, so not re-run; checked from author's own 062-output.txt.
1. NEEDED? Weak: worst run -13.5 on one of 51 files; 3 runs dominate x_ao_sz2 (+311), so the "tail" is itself outlier-driven.
2. ENHANCES? No. TEST +207.8 -> +211.8 (+4.0), CI [-2.5,+11.9] spans 0; 7 better / 17 worse; ex-top-3 files diff -6.9. Warm 120 TEST -64, 1800 TRAIN -24: non-monotonic = noise. Multiple testing is worse than stated: the output also shows 3 _bst and 3 _tsw variants on the same split (9 cells, not 3). No LOMO, +1 tick, or 5 s delay done. Rejection is sound.
3. SAFE? Nothing merged; main unchanged. Author's byte-identical claim on 9 arms x 51 files unverified but moot.
4. REGIME: x_ao_sz2 total is dominated by single-event runs (boxing 12-25, NBA Christmas); TEST third +181 vs TRAIN first third +0.0 shows one weekend carries it.
Resubmission would need: saved script, +1 tick, LOMO and leave-one-day-out, and gain surviving ex-top-3 files.
VERDICT: CLEAR (rejection upheld; no code to promote)

## 7. Decision (MANAGER)
REJECT (2026-12-26 06:55 UTC): not needed (one file of 51), no enhancement (TEST diff +4.0 CI [-2.5,+11.9] spans 0, 7 better/17 worse), Skeptic CLEAR on rejection. Nothing merged.
