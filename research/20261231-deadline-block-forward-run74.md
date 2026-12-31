# RESULT: deadline_block_h forward read on run 74 (rec 1798693853), pass 58 - OUT-OF-SAMPLE, inert
Script: pass57_deadline_block.py with files=[run 74 only], H in {0,24,72}, fresh Engine, qc 1.0 (scratch copy, not committed).
| H | active_only | champion | base | x_fav80 |
|---|---|---|---|---|
| 0 / 24 / 72 | +74.0 / +74.0 / +74.0 | -0.3 all | +39.2 all | +1.7 all |
Read: block never fired on run 74 (no non-sports BUY inside 72h of an event time that run). Sign-safe again: zero cost, zero gain. Pass-57 gain therefore still rests on one market (aimrc-google); keep as a free insurance loss-cut (x_ao_dl24 / x_ch_dl24), judge forward, do not expect P&L.
## Run 74 observation (no spec, n=1 market)
active_only +74.0 on 1121 fills, of which aec-nba-hou-gs-2026-12-30-v2 = +80.6 (so every other market sums to about -6.6). base +39.2 (hou-gs +48.4). Same market's NO leg gave x_fav80 +1.1. Winner concentration is the mirror image of the run-69/72 tails (single aec game decides the run): active_only variance is dominated by 1 game per run, so judge it ONLY by the pass-53 protocol (ex-top-run / ex-top-market), never by cumulative totals. Do not size up on the strength of run 74.
