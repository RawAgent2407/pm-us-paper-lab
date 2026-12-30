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
(pending)

## 7. Decision (MANAGER)
(pending)

## 8. Post-deployment review
(pending: judge per research/20261230-forward-judging-protocol.md)
