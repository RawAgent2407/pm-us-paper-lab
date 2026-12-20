# 024 extend buy band to extremes: min_bid/max_bid (research/20261220-extreme-band-extend.md)

Status: REJECTED (no code on main, no arm)
Author: analyst   Date: 2026-12-20 03:20 UTC   Touches: none shipped (scratch arms via params already in bot.py)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Question: 022 showed active_only winners trade at price extremes; would widening min_bid/max_bid beyond 0.10/0.90 add profit at cheaper fee p(1-p)? Evidence base: 25 rec files, active_only TRAIN -21.2 / TEST +140.9, base TRAIN -71.7 / TEST -79.0. Worst active_only TEST run -8.88.

## 2. Change (tested, not shipped)
- Existing params min_bid/max_bid only, no code change. Grid min_bid {0.10,0.05,0.03} x max_bid {0.90,0.95,0.97} on active_only and base (16 variants). Fresh Engine per file, all arms in one pass. main untouched, so existing arms are identical by construction.

## 3. Evidence
25 files (truncated file tolerated), 50/50 by time (12 train / 13 test); selection on TRAIN only. Paired 90% bootstrap of per-file P&L diff vs same arm at 0.10/0.90 (2000 resamples). Scripts: changes/024-extreme-band-extend.py, -stats.py.
| variant | TRAIN pnl (diff) | TEST pnl | TEST diff [CI90] | worst TEST run |
|---|---|---|---|---|
| active_only 0.10/0.90 | -21.2 | +140.9 | | -8.88 |
| ao 0.10/0.97 (TRAIN-best, +12.4) | -8.8 | +94.1 | -46.8 [-121.0,+1.8] | -6.58 |
| ao 0.10/0.95 | -22.5 | +108.5 | -32.5 [-98.0,+4.6] | -6.58 |
| ao 0.03/0.97 | -8.8 | +184.7 | +43.8 [-21.2,+115.2] | -6.58 |
| ao 0.03/0.95 | -24.7 | +180.9 | +40.0 [-6.1,+95.7] | -6.58 |
| ao 0.05/* | -38..-54 | +115..+122 | -19..-26 (CI spans 0) | -6.6..-8.9 |
| base 0.10/0.90 | -71.7 | -79.0 | | -19.13 |
| base 0.05/0.9 .. 0.03/0.97 | -135..-157 | -91..-117 | -12..-38 | -23..-30 |
- Lowering min_bid is clearly bad for base (TRAIN -63..-85, worse in TEST). Raising max_bid alone is flat for base (diff +2.1 / -4.8, CI spans 0).
- active_only: the only TRAIN-positive variants (max_bid 0.97) LOSE on TEST (-46.8, CI upper +1.8). The variants that win on TEST (min_bid 0.03) are TRAIN-negative (-3.5..-10.2); choosing them would be selecting on the test half, and their CI spans 0 anyway. Worst-run improvement (-8.88 -> -6.58) comes from max_bid >= 0.95 and is the only real signal, but small and not backed by P&L.
- 16 variants tried; no variant is TRAIN-positive AND TEST-positive with CI > 0. LOMO / +1 tick not run: primary criterion failed.

## 4. Alternatives considered
- Do nothing (chosen). 
- max_bid 0.95 only as a tail-risk cap on worst run: costs -32 TEST P&L (CI [-98,+5]) for a 2.3 smaller worst run; not worth it.

## 5. Risks and rollback
- None, nothing shipped.

## 6. Independent cross-check (SKEPTIC fills in)
- Re-ran 024 harness+stats myself (26 files incl. newest run 1797727143, so split is 13/13 vs author's 12/13): base TRAIN -70.6/TEST -84.1 (author -71.7/-79.0, same story); active_only TRAIN +17.4/TEST +174.8; worst runs -19.13 / -8.88 identical. Every ao variant has TEST diff <0 (-20..-129; CI spans 0 except ao 0.10/0.97 -128.7 [-283.9,-8.3]); every base variant TEST diff <=+2.1, min_bid<0.10 clearly bad (TRAIN -69..-93). The author's 'TEST winners' ao 0.03/* (+40) do NOT reproduce on 26 files (-21..-41): sign flips with one extra run = noise, confirming rejection. 16 variants, one split: multiple-testing alone would void any survivor. active_only baseline TEST is the known one-game-outlier set. Regime: Dec 17-20 weekend sports mostly. Safe: nothing shipped, main untouched (5432ac5).
VERDICT: CLEAR

## 7. Decision (MANAGER)
- REJECT (2026-12-20 03:50 UTC). Nothing shipped. Author's own table: no variant TRAIN-positive and TEST-positive with paired CI>0; the TRAIN-best (max_bid 0.97) loses on TEST (-46.8, CI upper +1.8); TEST winners are TRAIN-negative (would be selecting on test). Problem not shown to be needed. Skeptic section 6 still empty; rejection needs no Skeptic since nothing changes.

## 8. Post-deployment review
- n/a
