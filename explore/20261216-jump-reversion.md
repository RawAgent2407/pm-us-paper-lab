# 20261216 mean reversion after large mid jumps (hypothesis a, mid-only)  VERDICT: REJECTED
Method: 8 rec files (train 1-5, test 6-8). Event = mid moves >=th within 60s (non-overlapping 300s per market). Fade the jump as a TAKER: gross = -sign*(mid[t+300s]-mid[t]); net subtracts half-spread + fee 0.0695*p(1-p). Units = (file,market); bootstrap 90% CI over units.
| th | split | units/events | gross c [CI] | net c [CI] |
|---|---|---|---|---|
| 2c | train | 132/669 | +1.65 [0.90,2.48] | -5.08 [-6.07,-4.20] |
| 2c | test | 76/376 | +2.38 [0.85,4.02] | -6.07 [-7.73,-4.66] |
| 3c | train | 97/472 | +2.63 [1.48,3.92] | -6.12 [-7.50,-4.95] |
| 3c | test | 54/247 | +3.24 [1.18,5.66] | -7.86 [-10.15,-5.88] |
| 5c | train | 59/272 | +4.99 [2.93,7.05] | -7.01 [-8.77,-5.40] |
| 5c | test | 37/162 | +4.80 [1.56,8.34] | -8.40 [-10.42,-6.62] |
Gross reversion is real and replicates (jumps in thin books are partly quote noise) but is smaller than spread+fee in every cell. Not tradable as taker. Possible maker-side use (do not quote into the direction of a fresh jump / quote only the fade side) is untestable without fill sizes; not specified.
