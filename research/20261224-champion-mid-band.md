# Champion mid-price entry band 0.30-0.70 (`min_bid` 0.30, `max_bid` 0.70) (no code)
Pass 30, 2026-12-24. Status: LOSS CUT for champion / x_champ_notec ONLY; NEGATIVE for active_only-family arms (do not apply). Own replay, 44 rec files, halting 30 s tick, halves by file, NO CIs, 4 band widths on the same files = selection risk. Scripts 20261222-scripts/pass30_proto.py, outputs pass30_*.txt.
## Idea
Existing params. Quote only when best bid is 0.30..0.70. Rationale (hypothesis, unverified): sports favourite/longshot quotes at the extremes get picked off on news jumps; the mid band is where the champion's spread edge is. Earlier band passes (favourite-band 1214, extreme-band-extend 1220, band-min-spread 1223) tested entry bands for other arms or variable spread floors, not this min_bid/max_bid cut on the current champion.
## Spec
- `min_bid` 0.30, `max_bid` 0.70 on champion and x_champ_notec (arms.json override; BASE 0.10/0.90). Also try 0.20/0.80 as the milder arm.
## Result
| arm | band | qc1 TRAIN/TEST | worst | fills | fees | qc.25 TRAIN/TEST | worst |
|---|---|---|---|---|---|---|---|
| champion | 0.10-0.90 | +17.9/+7.0 (thirds +15.5/+22.2/-12.8) | -10.1 | 730 | 18.2 | +11.8/-3.0 | -8.2 |
| champion | 0.30-0.70 | +14.7/+13.5 (+12.5/+12.1/+3.5) | -2.0 | 403 | 10.7 | +7.8/+6.8 | -2.0 |
| champion | 0.20-0.80 | +5.9/+20.2 | -10.1 | 583 | 14.8 | +4.6/+3.1 | -8.2 |
| x_champ_notec | 0.30-0.70 | +15.8/+1.2 | -2.0 | 208 | 5.9 | +8.3/-1.7 | -2.0 |
| x_ao_pfx | 0.30-0.70 | +7.5/-36.9 (base +73.1/+8.8) | -27.8 | | | | |
| x_ao_sz2 | 0.30-0.70 | +32.5/+21.8 (base +65.5/+103.4) | -10.5 | | | | |
## Risks
Contradicting evidence: 0.05-0.95 on x_champ_notec gives TEST +37.7 (qc1) / +34.7 (qc .25), almost all from the last third, so the extremes are not uniformly bad; the effect is one or two markets. The -2.0 worst run means the -10 market sits outside the band; remove one market and the gain vanishes. Do NOT stack with x_ao arms (they lose P&L). Fills -45% shrinks the sample for the forward test.
## Expected effect
Champion: worst run -10 -> -2, fees -40%, P&L about flat (+-5). Rank: LOW-MEDIUM; forward arm only (champion fills are scarce, x_champ_notec already forward). Reject if ex-top-1-market comparison erases it.
