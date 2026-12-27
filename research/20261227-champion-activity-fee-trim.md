# Champion fee/loss trim via `min_recent_trades` 6-10 (NO CODE)
Pass 43, 2026-12-27. Own replay, 58 files, qc .25, same-file selection risk; script pass43_proto.py (arm champion).
## Idea
Champion ({skip_live, min_spread .02}) has min_recent_trades 0, so it quotes dead books. Gate on activity to cut fills and fees (fee is the known leak).
## Spec
Arm `x_champ_mrt10` = champion + `min_recent_trades: 10` (also try 6). Default off (0).
## Own result (qc .25)
champion mrt0: TRAIN +20 TEST -23 (thirds +8/+4/-16), fills 1104, fees 22.0. mrt6: +5/-4, fills 563, fees 7.2, paired +4 [-16,+23]. mrt10: +4/+4 (thirds +1/+3/+4, all positive), fills 413, fees 4.2, paired +11 [-14,+37], worst run unchanged -8.2.
## Risks
Paired CI spans 0; total P&L ~0 either way, gain is fewer fills. Gives up TRAIN P&L (+20 -> +4). Same-file selection. Not alpha: a fee/variance cut on the arm Manager keeps reverting to. Priority: LOW-MEDIUM, no-code forward arm.
