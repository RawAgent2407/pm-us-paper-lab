# 20261216 min-spread replication on 8 files + time-to-event profile (hyp b, d)  VERDICT: min-spread REPLICATES (still upper bound); time-to-event NOT USABLE
Method as in 20261216-min-spread-maker-markout.md (fill at touch, mark mid+300s, makers fee-free, per-(file,market) units, bootstrap 90%). Train = files 1-5, test = 6-8 (file 8 is new since the earlier note).
| min spread | train units/fills mean c [CI] | test units/fills mean c [CI] |
|---|---|---|
| any | 257/58384 +0.41 [0.11,0.79] | 178/30320 +0.40 [-0.10,1.02] |
| 0.015 | 136/4122 +1.94 [1.36,2.59] | 102/3843 +2.57 [1.71,3.69] |
| 0.02 | 136/3600 +1.96 [1.39,2.57] | 102/3395 +2.57 [1.74,3.60] |
| 0.03 | 91/1711 +3.00 [2.23,4.05] | 59/1818 +4.67 [3.02,6.36] |
Monotone, positive on both halves, CI excludes 0 on test with the new file. Same caveats: touch-fill assumption, exit at mid (flatten taker fee ~1.7c at p=.5 would eat most of it; hold-to-resolution or inventory-limited exits only).
Time-to-event: meta timestamp is mostly already in the past for traded markets (tte<0 for 291 of ~440 units) and the 0-168h buckets have <=7 units -> no pregame/live profile possible. Within the 7-60d bucket spread>=.02 markout +1.6/+2.7c (28 units test), consistent with the spread effect, not a separate time effect. Verdict: no tte rule; need event start times (not 'meta' end/close) and more pregame coverage.
Spec for ANALYST unchanged: arms of existing `min_spread` {0.015,0.02,0.03} (default off = current), accept if paired per-market diff vs champion CI90>0, >=100 units, fees incl. flatten. Prioritise 0.03 (strongest, but fewest fills: ~0.4 fill/unit/file).
