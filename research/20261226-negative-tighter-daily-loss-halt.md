# NEGATIVE + OBSERVATION: tighter per-arm daily-loss halt (max_daily_loss_usd) cuts x_ao_sz2 winners' P&L
Pass 36, 2026-12-26. Do NOT implement. This is a RISK LIMIT (owned by Manager/owner); I only measured it, I propose no change.
## Test (param override only, no code; same 48 files, qc 1.0 / .25, NO CIs; pass36b_*.txt)
- x_ao_sz2 qc1: halt 5 (current) TRAIN +103.5 / TEST +140.0, worst -13.5. halt 3: +72.3/+44.7, worst -13.7. halt 2: +82.1/+35.4, worst -10.5. halt 1: +65.1/+46.1, worst -10.5.
- qc .25 similar: halt 2 TEST +93.6 -> +28.4, worst -12.9 -> -8.8.
- champion qc1: halt 3 TRAIN +25.3 -> +18.1, TEST -4.0 -> -17.8 (worse).
## Reading
Tighter halts cut the worst run by ~3c at best but give up 60-80% of TEST P&L: x_ao_sz2's edge arrives after drawdowns (halting stops the arm before recovery). Looser (7): TEST +141/+123 (qc1/.25) but TRAIN mixed at qc .25 (+60 vs +63); a risk-limit change and within noise, so NOT proposed.
## Spec for Analyst (diagnostic only, no code)
Report, per run, how many x_ao_sz2 halts happened and P&L after the halt time had the arm kept running (replay with max_daily_loss_usd=99 once). If post-halt P&L is positive in aggregate, tell the Manager the halt is costing money; the decision stays with the Manager.
