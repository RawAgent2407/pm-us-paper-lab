# 071 - activity-scaled BUY size (act_n0): forward arms x_ao_act30, x_ch_act30
Status: IMPLEMENTED (forward-test only)
Author: analyst pass 105   Date: 2026-12-30 06:50 UTC   Touches: bot.py (param act_n0/act_drop, default 0 = off), arms.json (+x_ao_act30, +x_ch_act30; arms 10/14)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Loss-cutting for the money-makers. 68 rec files, fresh Engine per file (like a live run): active_only +114.6 total but worst files -17.6 (TRAIN) / -20.2 (TEST); champion -4.9 total, TEST half -25.9, worst file -10.1. Thin-but-alive markets (3-10 prints/30min) pass the min_recent_trades gate at full clip; adverse selection concentrates there.
- Source: research/20261229-activity-scaled-size.md (pass 50, 65 files, n0 chosen on all files). This pass re-tests it on 68 files with a chronological 34/34 split and a gate set before running.

## 2. Change
- act_n0 (default 0 = off), act_drop (default 1): mm BUY qty = int(qty * min(1, prints_in_window_min/act_n0)); qty<1 -> no BUY (dust). Sells untouched. Same print deque as min_recent_trades. Arms: x_ao_act30 = active_only + act_n0 30; x_ch_act30 = champion + min_recent_trades 3 + act_n0 30.
- Existing arms unchanged: replay of 68 files per-arm P&L before = after, byte-identical for all 8 arms: base -604.65, no_live -202.16, active_only +114.62, no_live_active -69.53, champion -4.87, x_fav80 +44.66, x_fav85 +37.19, x_fav_dip +50.04.

## 3. Evidence it helps
Split: files 1-34 TRAIN / 35-68 TEST. n0=30 was fixed from the researcher's list BEFORE this split (no tuning on TRAIN here). Variants tried: act60/act30/act120 for ao (all reported), act30 + mrt3-only control for champion = 5. Paired per-file diff, 90% bootstrap CI (4000), units = $ after modelled fees/slippage.
| arm vs base arm | TRAIN pnl vs | TRAIN paired [CI] | TEST pnl vs | TEST paired [CI] | worst TEST file |
| x_ao_act30 vs active_only | 116.2 vs 71.7 | +44.5 [-11.9,+100.2] | 150.4 vs 42.9 | +107.5 [+4.9,+246.5] | -20.1 vs -20.2 |
| ao act60 (not shipped) | 110.3 vs 71.7 | +38.6 [-7.2,+85.1] | 238.9 vs 42.9 | +196.0 [+67.5,+366.7] | -21.2 vs -20.2 (FAILS gate) |
| ao act120 (not shipped) | 127.9 vs 71.7 | +56.1 [-2.2,+108.9] | 265.0 vs 42.9 | +222.1 [+43.4,+435.4] | -22.0 vs -20.2 (FAILS gate) |
| x_ch_act30 vs champion | 19.1 vs 21.1 | -1.9 [-34.3,+33.7] | 8.1 vs -25.9 | +34.1 [+19.6,+50.6] | -1.2 vs -5.8 |
| x_ch_act30 vs champion+mrt3 | 19.1 vs 15.5 | +3.6 [-23.9,+35.6] | 8.1 vs 1.0 | +7.2 [-4.0,+19.3] | -1.2 vs -3.7 |
- Fills TEST: ao 13988 vs 10666; champion arm 343 vs 568. Gate (TEST>0 and worst TEST no worse): x_ao_act30 and x_ch_act30 pass; act60/act120 fail by $1-2 on the worst file so not shipped.
- Robustness: ex-top-3 files (all 68) paired: ao +43.1 (47 up/20 down), champion +4.7 (40/25); ex-top-3 TEST-only ao +15.5, ch +26.4: sign survives. Leave-one-market-out and +1 tick adverse NOT run (NOT proven). Caveats: TRAIN CIs include 0 for both; champion gain vs mrt3-only control is not significant (CI spans 0, i.e. most of the champion gain is the min_recent_trades gate, already implied by active_only); ao gain is replay-fill-model dependent (researcher: at queue credit .25 the gain is largely a smaller-clip effect) and fills rise 36%.

## 4. Alternatives
- Do nothing: loses the possible tail trim; costs nothing but champion TEST stays -25.9 in replay.
- Uniform smaller clip (order_usd): researcher control shows the same gain at qc .25 and none at qc 1; cannot change existing risk limits anyway.
- act60/120: larger replay gain but worst file worse than active_only, fails gate.

## 5. Risks and rollback
- More fills at smaller size under max_pos: more fee/slippage turnover; only helps if adverse selection in thin markets is real. Detect: forward paired P&L vs active_only/champion per run; kill rule: cumulative paired < -10 or worst run worse than active_only's. Revert: delete the two arms from arms.json (param is inert when off).

## 6. Independent cross-check (SKEPTIC)
2026-12-30 SKEPTIC, own harness (replay.Engine per file + live 30s eng.tick(), 68 files; note plain replay.py omits tick and gives different totals, e.g. active_only +206.9, so the tick harness is the one that matches live).
1. NEEDED? Partly. Recomputed: active_only +114.62 (TRAIN +71.71 / TEST +42.90, worst TEST -20.20), champion -4.87 (TEST -25.92). Problem is real for the champion TEST half only; the champion's worst file is -10.1, small. For active_only the tail loss is a modest -17/-20 per file against +115 total.
2. ENHANCES? Author table reproduced EXACTLY: x_ao_act30 TEST +150.37 vs +42.90, paired TEST +107.5 [+3.4,+241.2], TRAIN +44.5 [-10.1,+100.2] (CI spans 0), ALL +151.9 [+35.9,+300.3], ex-top3 +43.1, up/down 47/20; x_ch_act30 TEST paired +34.1 [+19.0,+50.9], TRAIN -1.9 [-33.2,+31.8], ALL +32.1 [-4.6,+71.4], ex-top3 +4.7. Weak points: (a) concentration: x_ao_act30 paired gain by day is 12-25 +106.9 of +151.9 (70%, one file +71.2); leave-day-out min +45.1, still positive; the gain is one holiday day (12-25), so regime-dominated; (b) 5 variants tried against one split, TRAIN CIs include 0 for both arms; (c) champion gain vs the mrt3-only control not significant (author says so); (d) fills +55% for ao (55,402 vs 35,703), a fill-model-sensitive smaller-clip effect; +1 tick adverse and 5s fill delay NOT run (still NOT proven); leave-one-market-out not run (leave-one-day-out and ex-top3 done: sign survives). Recording 1797504921.jsonl.gz is truncated (gzip EOF); it is a 1-fill file (-0.06), immaterial but replay.py will crash on it: fix replay.py to catch EOFError.
3. SAFE? Yes. Replayed old commit 56ff4bf vs d41a30a: all 8 existing arms per-file pnl and fills byte-identical on 68 files (0 mismatches). Diff touches only BUY qty scaling (<= original qty, default off) and the two new arms; no risk limit, halt or accounting change, inventory caps unaffected. Hand-derivation of P&L for 2 markets NOT done this pass (not claimed).
4. REGIME: 16 recorded days, 12-25 (Christmas NBA slate) supplies 70% of the ao gain and 12-20 and 12-22 are also large for active_only itself; one holiday day dominates, not a general result. Forward: active_only forward runs are weak (run 66 -4.16, run 65 -0.53, run 63 +3.65 halted), so the replay edge for the ao family has repeatedly failed forward (065/066 retired).
Forward-test only; promotion needs forward paired P&L vs active_only/champion positive on >=3 non-halted runs (author's kill rule: cumulative paired < -10).
VERDICT: CLEAR (forward-test only; any promotion/adoption beyond the two forward arms is OBJECTED to until the forward gate above is met, and +1 tick/5s-delay replay is run)

## 7. Decision (MANAGER)
2026-12-30 07:00 UTC: APPROVE forward test only. (a) needed: partly (champion TEST tail, ao worst file -20); (b) enhances: replay paired TEST CI>0 for both arms, worst TEST file not worse, but TRAIN CIs span 0, 70% of ao gain one day, +1 tick/5s delay not run; (c) Skeptic CLEAR, reproduces exactly; (d) paper-only, no risk limits touched, existing arms byte-identical. No promotion; prior replay-positive ao arms (051,054,065,066) failed forward. Kill: cumulative paired < -10 or x_ arm last 3 runs < -$3.

## 8. Post-deployment review
(pending: judge per research/20261230-forward-judging-protocol.md)

- Section 8 addendum (Manager 06:50 UTC Dec 31): x_ch_act30 runs 71-73 +0.22,-0.16,-3.93 = -3.87 on ~42 fills (< -3): RETIRED (main f2aa053). Replay prediction (champion TEST +34) not confirmed forward; whole change 071 NOT CONFIRMED, both arms gone.
