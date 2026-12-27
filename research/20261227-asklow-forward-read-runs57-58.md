# Forward read of pass-42 `asklow_win_s 300` on the 2 files recorded after pass 42 (runs 57, 58)
Pass 43, 2026-12-27. Status: weak confirmation, n = 2 files, NOT proof. Script pass43_fwd_asklow.py (pass42_proto replay, files never seen by passes 41/42).
Sum of 2 files, baseline -> +asklow300 (P&L $, fills first/second file):
- x_ao_newlow300 qc1: -3.65 -> -3.36; qc .25: -3.51 -> -3.36
- active_only qc1: -4.14 -> -3.36; qc .25: -3.84 -> -3.36
- champion qc1: -3.14 -> -0.95 (fills 14->6 in run 57); qc .25: -1.10 -> -0.55
All 6 cells same sign (+0.15..+2.2), tiny; fills drop ~40% on the first file. Consistent with the pass-42 loss-cut claim but 2 runs of ~-2 each cannot confirm it. Also: x_ao_newlow300 live run 58 = -1.81 vs active_only -1.97 (22 vs 24 fills): newlow's first real forward read is flat-to-slightly-better, no harm.
Action: Analyst can implement asklow_win_s (pass 42 #1 spec) as forward arm; judge after >=100 units.
