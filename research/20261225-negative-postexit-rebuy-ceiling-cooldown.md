# NEGATIVE: post-exit re-buy ceiling (`rebuy_below_exit_x`) and post-exit cooldown - do not implement
Pass 32, 2026-12-25. Own replay (46 rec files, halves by file, halting 30 s tick, qc 1.0 only, NO CIs, 9 variants x 3 arms on the same files). Script: 20261222-scripts/pass32_proto.py, outputs pass32_{champion,x_ao_sz2,active_only}.txt. No web source (own-data hypothesis: "do not chase price back up after we just sold").
## Idea
After a SELL fill in a market, block BUYs while bid+0.001 > last_sell_price - X (X in {0,.01,.02}; window 1800 s or whole run), or block all BUYs for CD in {300,900,1800} s after a sell.
## Result (TRAIN / TEST, worst run, fills)
| arm | variant | TRAIN/TEST | worst | fills |
|---|---|---|---|---|
| champion | base | +17.9/+7.8 | -10.1 | 771 |
| champion | ceiling .00..02 / cd 300-1800 | +8.9..+18.6 / +3.1..+9.4 | -10.1 (unchanged) | 744-779 |
| x_ao_sz2 | base | +65.4/+103.2 | -13.5 | 14083 |
| x_ao_sz2 | ceiling 0 / .01 / .02 (whole run) | +39.5/+52.5, +36.8/+27.5, +30.7/+12.5 | -14.5..-13.6 | 5411..3535 |
| active_only | base | +74.7/-107.6 | -20.2 | 13754 |
| active_only | ceiling .02 | +23.2/-31.5 | -8.2 | 4218 |
| active_only | cooldown 300-1800 | -98.9..-70.3 / -49.7..-54.8 | -38..-39 | 3400-4400 |
## Verdict
Champion: inert (worst run unchanged). x_ao_sz2 (the winner): both halves fall, fills drop 60-75%, so it removes the churn that earns its P&L; reject. active_only: ceiling .02 trims TEST loss (-108 -> -32) but TRAIN falls +75 -> +23 and it is a loser arm anyway; cooldown is clearly worse. Do not retest on champion/x_ao_sz2.
