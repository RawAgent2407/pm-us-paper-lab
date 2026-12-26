# NEGATIVE: long-window drawdown / run-up buy gates (do not implement)
Pass 38, 2026-12-26. Priority: none (documented to stop re-testing). Aimed at loss cuts of champion/x_ao_sz2; the result says x_ao_sz2's edge IS buying after drops.
## Idea
Skip BUYs when bid is >= d below the max bid of the last W s (falling knife, W up to 3 h, longer than the 900 s down-shock pause of pass 31) or >= d above the min bid (chasing run-up).
## Own replay (53 rec files, qc1, NO CIs; pass38_proto.py, pass38_*_q1.0.txt)
- x_ao_sz2 base +165.8/+155.2, worst -13.5. Drawdown gate (W 3600, d .05): +50.6/+31.8 (worst -1.8); d .10: +45.5/+78.7; (W 10800, d .10): +30.5/+74.6; (10800, .15): +35.0/+138.1. Run-up gate (3600, .05): +93.1/+42.8.
- active_only base +87.1/+63.8: drawdown 3600/.05 -0.1/-45.9; run-up 3600/.05 +63.3/-60.9, 10800/.10 +62.4/-31.1.
- champion base +29.6/-14.3: drawdown 3600/.05 +38.3/-11.7 (worst -8.3, the only mild positive), others -23.0..-21.7 TEST.
## Conclusion
Gating either direction kills x_ao_sz2 / active_only P&L; the maker edge sits in markets that moved. Only the champion at (3600,.05) improves slightly (one of seven cells, same files: ignore). No source needed; no spec to implement.
