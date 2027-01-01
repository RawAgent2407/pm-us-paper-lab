# Queue-realism: paper fills on tiny prints are optimistic (fill_min_print) - robustness arm, REPORT-ONLY
Pass 62 (2027-01-01). No web source needed: this is a property of bot.py Paper.on_trade (lines 127-135): ANY print at/through our price fills us (up to print size) with no queue position. A real resting order sits behind the visible queue at that price; small prints are consumed by orders ahead of us. Queue-priority effects on maker fill realism are standard microstructure (no specific PM-US source verified).

## Evidence (my replay, monkeypatch pass62_qfloor.py, 77 of 78 rec files; rec/1797504921 is a TRUNCATED gzip, gzip -t fails - Analyst/DATA should know)
Single run 78 (1798774407): active_only +630.3 (3496 fills) -> floor25 +499.5 (1738) -> floor100 +209.8 (790); base +4.1 -> +307 (floor25) -> +106: base SWINGS by hundreds of dollars from a fill-rule change = path-dependent, the big numbers are fill-model noise around one NFL market (aec-nfl-bal-cin, 7.47M shares tape, our 44k = 0.6%).
All 77 files (cumulative engine): 
- active_only: floor0 +25.8 (6834 fills) -> floor25 -3.4 (1839 fills)
- champion:    floor0 +31.6 (373 fills)  -> floor25 +15.3 (91 fills)
- base:        -0.5 (4602) -> +29.8 (1676)  (sign flips: not informative)
Read: ~half of champion's P&L and all of active_only's net survives no tiny-print fills only weakly. Not proof either way (no CIs, 2 variants, same files) but the winners are NOT robust to the most obvious fill-realism haircut.

## Spec for the Analyst (report-only, no strategy change)
- Param: fill_min_print, default 0 (off). Rule in Paper.on_trade: `if qty < fill_min_print: return` before matching. Try {10, 25, 100}. Optional second param fill_frac (default 1.0): scale print qty by frac, try {0.5, 0.25}.
- Needs: trade qty in rec/ (have: k='t' q). No book sizes needed.
- Use: add shadow arms x_champ_fmp25 / x_ao_fmp25 next to champion/active_only; judge whether champion stays > 0 forward. A promotion gate: champion must be positive at fill_min_print=25 (and ideally 100) on forward runs.
- Expected effect: P&L DOWN (this is a haircut, not an edge). Purpose = stop promoting on fill-model artefacts.
- Risk: qty thresholds are a crude proxy for queue-ahead; true queue depends on resting size (not recorded).
