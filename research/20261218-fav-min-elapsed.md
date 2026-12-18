# Fav mode: time since game start and calibration (insurance-demand step)
Priority 3 (ease: medium; diagnostic first). Status: UNTESTED hypothesis.
## Idea
Moshrefi reports sports calibration near perfect well before settlement but step-like in the final ~10 minutes, attributed to insurance-style demand. If true, a 0.85-0.90 price late in a game may be mis-calibrated in one direction (sign not known from the snippet), while an equal price early in a game behaves differently. `_fav` only requires now >= event start; it does not distinguish minute 5 from minute 150. Test whether win rate vs price differs by elapsed time.
## Sources
- Moshrefi, Prices, Probabilities, and Parlays https://arxiv.org/abs/2607.14430 (abstract snippet; sign and size NOT read).
- Contrary / mixed in-play literature: Croxson & Reade fast full adjustment to goals; Angelini et al reverse FLB in EPL https://www.ifo.de/DocDL/cesifo1_wp12122.pdf ; Ötting et al momentum overreaction (snippets). Sign is not settled.
## Spec
Step 1 (reporting, no param): extend fav-calibration-diagnostic: bucket entries by elapsed = (entry_t - meta start)/60 in {<30,30-90,90-150,>150 min} x price bucket {0.80-0.85,0.85-0.90,0.90+}; report n, win rate, mean entry, P&L per $. Note meta start = min(gameStartTime,endDate), so elapsed is only approximate; flag games where endDate<gameStartTime.
Step 2 (param): fav_min_elapsed_min = 0 (off). Try {30, 60, 90}; fav_max_elapsed_min = 0 (off, try 150 to drop long overtime/rain-delay tails). Rule: skip entry while (now-ev)/60 outside the window.
Data: rec snaps plus slug meta start (already used by `_fav`).
## Expected effect
Unknown sign. If late entries carry the edge, P&L per $ rises at fewer trades; the step claim predicts the effect is concentrated in the last minutes, which elapsed time only crudely proxies (sports differ in length: NBA ~150 min, NFL ~190, soccer ~110).
## Risks
Cutting to subgroups with n~5 per cell is snooping; no hypothesis test is possible before ~100 games. Do not promote on this.
