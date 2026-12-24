Researcher pass 28, 2026-12-24. PAPER ONLY. Same replay/script as 20261224-prefix-allowlist-active-only.md (pass28b_proto.py).

## Idea
Champion {skip_live, min_spread 0.02} trades mostly pregame/long-dated markets. Dropping championship futures (`tec-`) removes 35% of fills and 40% of fees; P&L does not fall.

## Spec
- Uses the same `skip_prefix` param as the active_only spec (default [] = off). Try skip_prefix {tec} and {tec,asc}. Forward arm: `x_champ_notec` = champion + skip_prefix [tec].
- Data: slug only.

## My numbers (TRAIN/TEST, worst run, fees, fills)
| qc | control | skip tec | skip aimrc | skip asc,tec,aimrc,aachc |
|---|---|---|---|---|
| 1 | +17.5/+11.2, -10.1, 17.2, 717 | +21.9/+15.0, -10.1, 10.5, 467 (thirds +17/+17/+2.8) | +17.2/-3.5 (worse) | +20.2/-1.7, -0.9, 152 fills |
| .25 | +11.7/-0.3, -8.2, 15.5, 816 | +11.3/+4.3, -8.2, 10.4, 527 | +11.6/-5.0 | +12.1/-1.2, -0.8 |
Honest read: +4 over 42 files, last-third sign flips from -0.2 to +2.8 (qc1) and -3.7 to +0.3 (qc .25), worst run unchanged. aimrc is where champion's P&L lives: skipping it hurts TEST, so do NOT skip aimrc (the same market that loses in active_only). Small, one prefix, selected on these files. Rank: LOW-MEDIUM; value is fewer fills/fees (less sim-fragile futures flow) not alpha.

## Risks
Tiny dollars, no CI, one grid. Treat as a fee/fill-count trim; reject if forward champion fills do not drop >=30%.
