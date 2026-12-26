# NEGATIVE: inventory-age time-stop (forced exit of stale inventory)
Pass 36, 2026-12-26. Priority: do NOT implement. Loss-cut aimed at champion / x_ao_sz2.
## Idea
Param `stale_exit_s` (default 0 = off): if a market's inventory has been held >= stale_exit_s, replace the SELL with SELL at bid - 0.005 (taker-like, conservative slippage); variant `stale_gap=1` also stops BUYs while stale.
## Sources
No external source: the idea is the standard inventory-aversion argument (Avellaneda-Stoikov style, e.g. arXiv 2510.15205 / 2607.17991, preprints, not replicated for Polymarket US). Own replay only.
## Result (48 rec files, qc 1.0 / .25, halves by file, NO CIs; scripts research/20261222-scripts/pass36_proto.py + pass36_*.txt)
- champion qc1: base TRAIN +25.3 / TEST -4.0. stale 3600: -19.1 / -24.7. 7200: +7.1 / -8.7. 14400: +25.3 / -5.0 (inert/slightly worse). qc .25 same pattern (3600: -32.5/-18.6).
- x_ao_sz2 qc1: base +103.5 / +140.0 -> 3600: +89.2 / +127.6; 7200: +103.3/+137.3; 14400 unchanged. Worst run stays -13.5 at every setting.
- stale_gap adds nothing.
## Why it fails
Held inventory mostly mean-reverts or gets filled passively later; crossing the spread early pays the spread and never cuts the worst run (the worst run is not stale inventory). Consistent with earlier negatives (exit-decay, roundtrip-loss-lock, post-exit rebuy).
