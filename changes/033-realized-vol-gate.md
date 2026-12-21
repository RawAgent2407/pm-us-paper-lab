# 033 Realized-volatility gate (rv_win_s / rv_max)

Status: REJECTED
Author: analyst (pass 33)   Date: 2026-12-21 ~11:00 UTC   Touches: scratch bot.py only (patch in 033-scratch-patch.diff); NO change to main, arms.json unchanged (10 arms)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Run 30 (1797807672): active_only -19.48 (175 fills, HALTED), base -6.96 (halted), champion -6.73 (17 fills, halted), no_live -15.26. Large-n arms keep losing runs; worst TEST run of active_only is -28.5, champion -23.7 over 30 files. A gate that skips buys while a market is repricing is a candidate loss cutter (research/20261219-realized-vol-gate.md, priority 2).
- Evidence the loss is concentrated in volatile live games: research note (run 21 same-game lottery). Not yet quantified; this report quantifies it by the gate itself.

## 2. Change (exactly what)
- Scratch only: BASE params `rv_win_s=0` (off), `rv_max=1.0`; in Engine.allowed: if rv_win_s>0 and max(mid)-min(mid) over last rv_win_s (from existing Engine.mids, includes current snap, no look-ahead) > rv_max then no buys (sell-only).
- Default OFF, so existing arms are unchanged by construction; not shipped, so no byte-identical proof needed (controls base/active_only/champion in the same run use the unpatched path).

## 3. Evidence it helps (will it ENHANCE the bot?)
- 30 rec files, 50/50 time split (15/15). 18 variants = windows {300,900}s x rv_max {0.02,0.04,0.08} x arms {base, active_only, champion(min_spread .02)}. Fees + fill model unchanged. Output: 033-output.txt.
- TEST (units = run files), P&L after fees:
  - active_only +139.75 -> -15.8..-44.7 (paired diff -155..-184, CI90 all < 0); TRAIN +8.5 -> -19..-50 (also worse).
  - champion +163.50 -> -1.9..+16.0 (paired -147..-174, CI90 < 0); TRAIN +8.7 -> +5.6..-33.
  - base -100.35 -> -102..-124 (paired -1.8..-23.5, CIs span 0 except rv300_0.08 [-58.8,-2.0]); TRAIN worse too.
- Worst single TEST run does improve (active_only -28.5 -> -4.8..-17.4; champion -23.7 -> -2.8..-6.9), but only because fills drop 60-85% and the winners vanish with the losers.
- Every one of 18 variants is lower than its control in BOTH halves. Nothing to pick on TRAIN, so no TEST-tuning issue. LOMO/+1 tick not run (sign is uniformly negative).

## 4. Alternatives considered
- Do nothing (chosen): wins of active_only/champion come from volatile in-game repricing; the gate removes them.
- Gate live markets only / asymmetric (drop-only) variant: toxicity-cooldown family already rejected (changes 005/018); a vol gate that kills 60-85% of fills cannot be rescued by a looser threshold since 0.08 still halves P&L.

## 5. Risks and rollback
- None shipped. Nothing to revert.

## 6. Independent cross-check (SKEPTIC)
- pending: re-run 033-realized-vol-gate.py with a scratch bot.py = main bot.py + 033-scratch-patch.diff (~3.5 min, 8 procs), then 033-analyze.py out.json.

## 7. Decision (MANAGER)
- pending (REJECT proposed).

## 8. Post-deployment review
- n/a (rejected). Rejected, do not retest: rv_win_s/rv_max on base/active_only/champion at 0.02-0.08, 300-900s.
