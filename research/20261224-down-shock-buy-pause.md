# Falling-knife pause: skip BUY after a mid DROP (`dshock_win_s`, `dshock_drop`) - loss cut for champion / x_ao_sz2 / active_only
Pass 31, 2026-12-24. Status: SMALL, CONSISTENT-SIGN loss cut on worst run; P&L effect noisy. Own replay, 44 rec files, halting 30 s tick, halves by file, NO CIs, ~12 variants x3 arms on the same files = selection risk. Scripts: 20261222-scripts/pass31_proto.py, pass31b_proto.py, pass31c_proto.py; outputs pass31*_*.txt.
## Idea
Do not post a new BUY when the mid has FALLEN by >= X within the last W seconds (post-drop quotes are adverse-selection prone: informed sellers/news already moved the book and our resting bid is the stale one). Exits are untouched (same as `allowed=False`). Only the DOWN direction works: pausing after RISES is neutral-to-negative, and the symmetric |move| pause kills the alpha of x_ao_sz2 (see 20261224-negatives-endstop-and-symmetric-shock.md).
## Sources
No primary source for Polymarket US. General adverse-selection / quote-pull logic (Bartlett & O'Hara, Kalshi adverse selection, NBER f243677; Robust Market Making "To quote or not to quote" arXiv 2508.16588, search snippets only, not read in full). Treat as an own-data hypothesis; blogs/Twitter claims unverified.
## Spec (new code in bot.py strategy/allowed; default off)
- `dshock_win_s` (default 0 = off), `dshock_drop` (default 0.0).
- Rule: keep per-market deque of (t, mid) (Engine.mids already holds 3 h). If `mid_ref - mid_now >= dshock_drop`, where `mid_ref` = first mid with t >= now - dshock_win_s, then treat the market as not allowed for BUYS this tick (exits unchanged).
- Grid: (win, drop) in {(300,0.02), (600,0.03), (900,0.04)}.
- Arms: champion, x_ao_sz2, active_only (+ x_champ_notec). Data: rec/ only (bid/ask snapshots); no sizes needed.
## Result (TRAIN / TEST, thirds, worst run, fills)
| arm | qc | variant | TRAIN/TEST | thirds | worst |
|---|---|---|---|---|---|
| champion | 1 | base | +17.9/+7.4 | +12.3/+18.7/-5.7 | -10.1 |
| champion | 1 | 300/.02 | +28.1/+3.8 | +22.5/+18.1/-8.9 | -3.8 |
| champion | 1 | 900/.04 | +34.7/-0.6 | +29.1/+12.6/-7.6 | -3.1 |
| champion | .25 | base | +11.8/-2.9 | +6.5/+7.8/-5.4 | -8.2 |
| champion | .25 | 300/.02 | +18.6/-4.2 | +14.9/+4.6/-5.2 | -3.8 |
| champion | .25 | 600/.03 | +21.1/-2.1 | +17.5/+6.8/-5.3 | -2.2 |
| x_ao_sz2 | 1 | base | +65.5/+103.2 | -4.0/+179.6/-7.0 | -13.5 |
| x_ao_sz2 | 1 | 900/.04 | +44.5/+176.7 | +25.6/+39.1/+156.6 | -8.8 |
| x_ao_sz2 | .25 | base | +39.5/+64.0 | -11.5/+124.5/-9.5 | -12.9 |
| x_ao_sz2 | .25 | 600/.03 | +36.3/+187.7 | +16.2/+57.9/+149.9 | -8.0 |
| active_only | 1 | base | +77.0/-109.2 | -21.3/+73.6/-84.5 | -20.2 |
| active_only | 1 | 300/.02 | +18.3/-7.9 | -33.3/+80.7/-36.9 | -13.2 |
| active_only | .25 | base | +23.0/-92.0 | -32.9/+36.0/-72.1 | -21.7 |
| active_only | .25 | 600/.03 | +5.9/-51.3 | -34.0/+43.5/-54.8 | -21.3 |
## Risks
- Champion: worst run -8..-10 -> -2..-4 consistent at both qc, TRAIN up, but TEST is flat/down (+7.4 -> +3.8 / -0.6 at qc1); gain is risk trim only, not alpha.
- x_ao_sz2: TEST gain is almost all one third (+150); TRAIN falls (+65 -> +44, qc1) so the P&L effect is not established; worst run improves -13 -> -8 at both qc.
- active_only: TRAIN falls by 20-60 while TEST improves by 40-100; look at total (qc1 -32 -> +10; qc .25 -69 -> -45), still weak.
- Grid picked on the same 44 files; fills fall 15-40% for the ao arms (check it is not just fewer lucky fills).
## Expected effect and rank
Worst-run cut about -10 -> -4 (champion), -13.5 -> -8.5 (x_ao_sz2), P&L change unproven (+-). Rank: MEDIUM (cheap code, ~15 lines). Judge on: worst run, last third, +-1 tick and qc .25; reject if both TRAIN and TEST fall on x_ao_sz2 at qc .25.
