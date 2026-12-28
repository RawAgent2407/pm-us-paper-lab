# Forward read: x_ao_newlow_asklow300 runs 60-61 (pass 46) - decision input, no code
Source: summary.json arms (live forward runs, not replay).
- Run 60 (1798411889): asklow300 -8.99 (193 fills, halted) vs active_only -18.78 (125, halted): +9.8.
- Run 61 (1798432027, 10.9k trades): asklow300 -2.64 (350 fills, NOT halted) vs active_only -15.61 (324, halted): +13.0. Note +13.67 came from ONE market (aec-nfl-jax-dal) and -10.6 from tsc-55.5; concentration again.
- Paired forward sum over 2 runs: +22.8 vs active_only. Both absolute results are still losses; asklow is a loss-CUTTER vs ao, not a profit source in forward data.
- Same rec files in replay (qc1) show +137 TEST, forward absolute is negative: replay dollars are optimistic (queue credit / no halting-blind difference), per MANAGER notes.
Recommendation: keep the HOLD arm through run 62-63 (manager kill rule: sum < -3 without beating ao is NOT triggered; it beats ao 2/2). n=2 runs, one-market driven: no promotion evidence. Cheap check for Analyst: report asklow-vs-ao paired per market excluding the top market each run.
Also: champion runs 60-61 = +3.54, -0.01 (fwd 59-61 = +1.43); still no promotion case (standing objection 036).
