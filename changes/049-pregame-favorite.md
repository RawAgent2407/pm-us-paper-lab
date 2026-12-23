# 049 pregame favorite / pregame drift (new strategy after SWITCH run 1797988867)
Status: REJECTED
Author: analyst   Date: 2026-12-23 09:30 UTC   Touches: none (no code)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- ROTATION newest = SWITCH (run 1797988867, x_fav80 lost $3.70 on 3 fills -> x_fav85). Rule: invent one new mechanism. Chosen: PREGAME favorite (buy a heavy favorite 0.25-4h BEFORE start, hold to result) and PREGAME DRIFT (mid at start-L vs start-60s). Existing fav arms only enter in-game; pregame is untested.
- Evidence of need: none. Data coverage: 39 rec files (1 truncated, read tolerant), 565 slugs with start meta, only 73 aec- single games, 62 resolved (final bid>=0.98 or ask<=0.02), and only 14 of them have >=3h of pre-start book followed by in-game data.

## 2. Change (exactly what)
- None shipped. Offline scripts only: changes/049-pregame-fav.py, changes/049-pregame-drift.py. Taker entry ask+0.005 slip, fee 0.0695*q*p*(1-p), $5 clip, spread<=4c, 50/50 time split of games (first half = tune, second = report). Existing arms untouched, so byte-identical trivially.

## 3. Evidence
- Pregame favorite, band 0.6-0.97 (all bands with n<5 dropped): L=0.25h n=11 first-half -6.88 / TEST -15.87; L=0.5h n=6 -2.46 / -15.28; L=1h n=7 -9.51 / -13.35; other L and narrower bands have n<5. TEST negative in every cell with n>=5; no CI possible at n~3-5 per half.
- Pregame drift: markets with a tight book (<=5c) at start-1h AND start-60s: n=5; at start-3h: n=2. Untestable.
- Variants tried: 5 lead times x 4 bands = 20 cells (reported all with n>=5). Nothing positive, so no multiple-testing issue.
- Cause: recordings are made while games are live (lead windows are short), so pregame coverage is tiny; this is a data gap, not a proven absence of edge.

## 4. Alternatives considered
- Do nothing: chosen (REJECTED). 
- Pool pregame with non-game markets: calibration of non-game markets already rejected (research 20261221c, n<=26).
- Wait for a recorder change that starts earlier: needs DATA ENGINEER (request in NOTES).

## 5. Risks and rollback
- None; no code changed.

## 6. Independent cross-check (SKEPTIC)
- NEEDED? No: n<=11 per cell, 14 usable games; no problem shown. ENHANCES? Nothing shipped; author's own TEST is negative in every cell with n>=5 (-13..-16). 20 cells, none positive, so no multiple-testing leak. Not re-executed (input pickle absent). SAFE: no code. REGIME: recordings start mid-game, 73 single games, one window; data gap, not proof of no edge. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
- REJECT (no code shipped). Agree: problem not shown, evidence negative / untestable (n<5 per cell). Data gap noted for DATA ENGINEER (earlier recorder start for aec- games). Skeptic section 6 still pending. (Manager 2026-12-23 09:55 UTC)

## 8. Post-deployment review
- n/a
