# NEGATIVE: spread relative to the market's own 3 h median (`rel_spread_lo/hi`)
Pass 29, 2026-12-24. Do NOT implement. Own replay, 43 files, halting tick, qc 1.0, NO CIs.
## Idea
Quote only when the current spread is unusually wide (or not unusually wide) versus the market's own trailing-3 h median spread (needs >=10 samples). Inventory-risk/adverse-selection logic (Avellaneda-Stoikov style) could favour either direction.
## Spec tested
BUY only if lo <= spread/median <= hi; variants (lo,hi) = (0,1.0), (0,1.5), (1.0,99), (0.7,99).
## Result
- champion (base +17.5/+10.4): (0,1.0) +9.2/+10.1; (0,1.5) +14.7/+8.9; (1.0,99) +21.0/-3.7 (last third -15.9); (0.7,99) +24.3/+3.3. All worse or equal on TEST.
- active_only (base +40.9/-60.8): (0,1.0) -2.4/-55.9; (0,1.5) +5.0/-62.5; (1.0,99) +12.2/-64.4; (0.7,99) +14.9/-60.1, worst run -26..-24 (worse). TRAIN gets worse in every cell.
Conclusion: relative spread carries no usable signal beyond absolute spread (already covered by min_spread / spread_size). Closed. Output: research/20261222-scripts/pass29_output.txt.
