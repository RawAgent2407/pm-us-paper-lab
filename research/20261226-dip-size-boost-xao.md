# Dip-conditional size boost (x_ao_sz2 only, LOW, follow-up of the negative gate result)
Pass 38, 2026-12-26. Priority: LOW. Idea derived from the finding that gating dips halves x_ao_sz2.
## Spec
- Params `dip_win_s` (default 0 = off), `dip_drop` , `dip_mult`. If bid <= max bid of last dip_win_s - dip_drop then BUY qty *= dip_mult (still capped by max_pos_usd / exposure). Try dip_win_s 3600, dip_drop .05, dip_mult {1.5, 2}. Variant `nodip_mult` 0.5 for non-dip times.
- Data: bid history per slug already in rec/.
## Own replay (53 files, qc1, NO CIs; pass38c_proto.py)
- x_ao_sz2 base +165.8/+155.2, worst -13.5: mult 1.5 +226.1/+175.9 (worst -14.4); mult 2.0 +128.4/+192.6 (worst -20.3, non-monotone); nodip 0.5 +192.1/+158.2 (worst -12.9, fees 8.3 vs 11.4).
- champion: mult 1.5/2 TEST -27.8/-30.8 (worse); nodip 0.5 +25.4/-8.8 (fees 22.0 -> 16.1).
## Risks
Tail concentration (x_ao_sz2 is top-3-run dependent, see pass 33 audit); larger size on dips raises worst run; mult 2 worse than 1.5 means noise. Does not cut losses. Only worth an arm if the Manager wants more upside; judge ex-top-10 markets.
