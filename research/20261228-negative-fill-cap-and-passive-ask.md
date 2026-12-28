# NEGATIVE: max_fills_per_hour cap and passive ask pad (pass 47)
Idea: (a) cap fills per market per hour (existing engine param `max_fills_per_hour`, never swept) to stop whipsaw-game accumulation; (b) `_askpad`: SELL at ask-0.001+pad (0.002/0.005) to earn more per exit.
Sources: no new primary evidence. Search snippets only: Bartlett & O'Hara NBER f243677 (one-sided flow predicts maker losses in single-name markets), arXiv 2605.00864 (Polymarket sports book stress concentrated in final live minutes), arXiv 2607.14430. Nothing on Polymarket US exits. Not verified.
Method: own replay, 61 rec files, qc 1.0/.25, halves by file, same-file selection risk, no CIs. Script research/20261222-scripts/pass47_proto.py.
## Results (TRAIN/TEST, worst run)
active_only qc1 base +52.9/+13.7 worst -23.8. cap 3: -69.7/-76.4 (-20.3); cap 6: -111.8/-103.3; cap 10: -110.1/-99.3; cap 20: -19.9/-117.2. qc .25 same pattern (all negative). Cap kills the volume alpha (fills 20k -> 4-6k).
active_only askpad .002: -25.5/-120.1; .005: +5.6/-110.6 (qc .25 TEST -190/-177). Passive exit loses fills and strands inventory.
champion qc1 base +31.1/-23.9 worst -10.1. cap 3: +21.6/-16.7 (total +4.9 vs +7.2, worst unchanged); cap 6/10/20 ~ base. qc .25 cap 6: +12.3/-12.3 vs +14.4/-16.6 (total 0.0 vs -2.2). Worst run never cut.
## Verdict
Do NOT implement either. No spec for the Analyst. Cap on champion is within noise (+-3) and reduces TRAIN.
