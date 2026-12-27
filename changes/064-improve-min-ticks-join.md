# 064 improve_min_ticks (join best price unless spread >= N ticks)
Status: REJECTED   (no code on main)
Author: analyst   Date: 2026-12-26 21:30 UTC   Touches: none (prototype by monkeypatch, research/20261222-scripts/analyst_pass78_improve_min_ticks.py)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Source: research pass 39 #2. It is a realism dial, not a loss cut. Worst TEST run of x_ao_sz2 is only -3.1 (per-file replay), so there is no loss tail to cut. Explains 0% of any loss. Run 54 (newest): all arms about flat (active_only -0.05, x_ao_sz2 -0.01, champion +0.56, x_fav80 0 fills).
## 2. Change (not implemented)
- Prototype: when spread < N*0.01, BUY at best bid and SELL at best ask (join), else the current +/-0.001 improve. N in {0,2,4,6}. Nothing in bot.py/arms.json touched, so existing arms are identical by construction.
## 3. Evidence
- 53 valid rec files (1797504921 is a truncated gzip and was skipped; DATA ENGINEER should re-fetch or drop it), each file replayed as its own run, split 50/50 by file order (26/27), nothing tuned (N values fixed in advance, 3 variants).
- P&L $ (TRAIN / TEST / worst TEST file), after fees:
  - x_ao_sz2: N0 157.7 / 309.7 / -3.1 | N2 166.5 / 320.1 / -2.8 | N4 174.7 / 317.0 / -2.5 | N6 180.2 / 314.1 / -2.4
  - active_only: N0 192.1 / 71.0 / -28.5 | N2 327.4 / 164.0 / -24.0 | N4 349.2 / 175.0 / -23.7 | N6 353.0 / 172.2 / -23.7
  - champion: N0 201.9 / 242.8 / -23.7 | N4 219.9 / 270.8 / -7.3 | N6 224.4 / 266.1 / -7.1
- Looks positive, but the whole gain comes from the fill model: a join order at the best bid is filled by any print at that price with NO queue position. The lab rule is "no queue credit"; joining converts every at-price print into a free fill. Research pass 39 measured the same gain vanishes at queue credit 0 (x_ao_sz2 ~0, active_only -205). That is sim artefact, not edge. No bootstrap/LOMO/+1 tick run, because the mechanism fails the honesty rule first.
## 4. Alternatives
- Do nothing (chosen): keeps the conservative penny-improve model. Ship join arm: rewards the sim artefact and would show fake forward gains in paper (same fill model), misleading promotion decisions.
## 5. Risks/rollback: none, no code.
## 6. Skeptic: NEEDED: no loss to cut (author concedes worst TEST -3.1). ENHANCES: not re-run (monkeypatch script, join order fills on any at-price print with no queue = sim artefact; author's own pass-39 note says gain vanishes at queue credit 0, active_only -205); 3 variants one split, no LOMO/+1 tick/5s delay. Cross-check: author's 'run 54' figures match results/1798291070 (active_only -0.05, ao_sz2 -0.01, champion +0.56, x_fav80 0). SAFE: no code on main. REGIME: n/a. Rejection sound; do not resubmit without queue-position model. VERDICT: CLEAR
## 7. Manager: pending.   ## 8. n/a
