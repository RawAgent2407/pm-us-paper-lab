# Raise `min_recent_trades` 3 -> 6 on x_ao_newlow300 (activity gate, NO CODE)
Pass 43, 2026-12-27. Status: POSITIVE at qc 1.0, borderline at qc .25. Own replay, 58 rec files, halting 30 s tick, 3 variants on same files = selection risk. Scripts: 20261222-scripts/pass43_proto.py (args: arm qc variant_idx; variants {}, mrt6, mrt10, mrt3+window_min10).
## Idea
active_only family = `min_recent_trades 3` in 30 min. Stricter activity = only quote markets where prints are frequent, so the at-price print credit is real and stale/dead books (where our penny-improved bid sits and gets picked off) are skipped. Existing param, arms.json override only. No external source: pure own-data hypothesis (activity filter; Bartlett & O'Hara Kalshi adverse-selection paper https://conference.nber.org/conf_papers/f243677.pdf suggests informed flow concentrates in thin single-event books, snippet only, not Polymarket US).
## Spec (Analyst, arms.json only)
- New arm `x_ao_nl300_mrt6` = x_ao_newlow300 + `min_recent_trades: 6` (default stays 3). Optional `_mrt10` as second cell.
## Own result
| arm | qc | variant | TRAIN | TEST | thirds | worst | fees | paired vs mrt3 (95% boot) |
|---|---|---|---|---|---|---|---|---|
| x_ao_newlow300 | 1.0 | mrt3 | +98 | +99 | +54/-9/+152 | -20.5 | 35.0 | - |
| | 1.0 | mrt6 | +126 | +190 | +51/+32/+233 | -20.5 | 26.7 | +119 [+22,+263], up 40/dn 11 |
| | 1.0 | mrt10 | +116 | +228 | +56/+16/+272 | -21.0 | 14.2 | +147 [+32,+316] |
| | .25 | mrt3 | +60 | +47 | +32/-11/+87 | -14.0 | 32.8 | - |
| | .25 | mrt6 | +52 | +104 | +29/-14/+141 | -14.0 | 24.5 | +48 [-10,+126] |
| | .25 | mrt10 | +52 | +107 | +25/-10/+144 | -22.9 | 11.1 | +52 [-53,+170] |
## Risks
- Gain is mostly the last third (+152 -> +233); TRAIN down at qc .25 (-8). Top-3 files carry ~75-90% of the paired gain (top3 +92 of +119). Worst run NOT cut. qc .25 CI spans 0. mrt10 loses worst run at qc .25 (-22.9), so mrt6 is the cell to forward-test; window_min 10 variant is mixed (TEST flat), ignore.
## Priority: MEDIUM (free to try, fee cut 24% at mrt6, but not a tail cut; judge on files after run 58).
