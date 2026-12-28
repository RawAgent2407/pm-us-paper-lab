# NEGATIVE: bid-range caps and near-zero-memory BUY skips (run-59 cle-bal motivated)
Idea: stop BUYs once a market (or its game family, first 6 slug tokens) has swung >= R inside the run (`_rng`, `_grng`), or while the bid was <= m within the last L s and has bounced (`_lml`, `_lmm`; dead-cat bounce). Source for motivation only: arXiv 2508.20225 / NBER f243677 (snippets: informed flow/adverse selection near resolution; no sports pause-after-jump evidence found; a pause rule must separate transient from permanent repricing). Web: 1 search, nothing testable beyond this.
Own replay, 59 rec files, qc 1.0, halves by file (TRAIN/TEST), same-file selection risk, no CIs:
- active_only base TRAIN +71.7 / TEST +35.7. `_rng` .4: -4.4/-40.6; .6: +70.3/-13.2; `_grng` .5: -2.5/+5.0; .7: +66.9/+82.0 (TRAIN flat, worst -21.5 not cut).
- x_ao_newlow300 base +98.2/+78.3. `_rng` .4: -0.4/-26.9; .6: +57.8/+37.5; `_grng` .5: -15.3/+44.3; .7: +88.7/+127.4.
- champion: inert/worse everywhere (TEST -33.8 base; none cut worst -10.1).
- lowmem (1800s,<=.08): active_only +52.2/-14.3; newlow300 +42.3/+35.5 (halves P&L). (3600s,<=.10) worse.
**Verdict:** the winners earn in volatile games; range caps remove that alpha and NONE cuts the worst run (-20.6/-20.8 unchanged; cle-bal loss survives because inventory is built before the range threshold trips). Do not implement. Only `_grng 0.7` rose on TEST (+46 vs active_only) but TRAIN fell, worst not cut: LOW, optional forward arm `game_range_cap=0.7` (default 0) if the Analyst wants one; not recommended over waiting for data.
