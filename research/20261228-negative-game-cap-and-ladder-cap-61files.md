# NEGATIVE / weak: per-game USD cap and same-type line-ladder cap, re-tested on 61 files (pass 46)
Do NOT implement game_cap_usd (cf. changes/047, rejected on 38 files; this re-test agrees and extends it to the new arms).
## Idea
Run 61: active_only lost -16.9 and -15.7 on two correlated totals lines of one game (tsc-nfl-jax-dal 55.5 / 56.5). Cap correlated inventory per game (`_gc`) or allow only one open line per (type, game) for asc/tsc (`_gl`).
## Sources
None new; correlated-inventory rationale only (own finding). Web search this pass (Polymarket fees/rebates): docs pages conflict on sports rebate (15% vs 25%) and describe the Nov-2026 change for the international/DeFi venue, not Polymarket US; nothing verified for US. No fee change to model.
## Test (own replay, 61 rec files, halting 30 s tick, qc 1.0 / .25, halves by file, NO CIs, same-file selection risk)
Script research/20261222-scripts/pass46_proto.py; outputs p46_*.txt.
- Game cap `_gc` (held cost across all markets sharing game key; BUY blocked when >= cap):
  - active_only qc1: base TRAIN +52.3 / TEST +15.8 -> cap10 +90.1/+6.6, cap7.5 +68.6/-7.3, cap5 +80.0/+6.3. qc .25: -7.7 TEST -> cap5 -33.3, cap7.5 -29.7. Not monotone, worst run -23.8 -> -15.8..-19.8 only.
  - x_ao_newlow_asklow300: EVERY cell worse (qc1 TEST +137.1 -> +92.4 at cap5; qc .25 +65.7 -> +29.4/+38.1).
  - champion: inert (<=0.1 difference).
- Ladder cap `_gl` (block BUY if another asc/tsc line of same game holds inventory):
  - active_only qc1 TRAIN +52.3 -> +65.2, TEST +15.8 -> +31.1; qc .25 TRAIN +3.1 -> -12.9, TEST -7.7 -> +8.1 (sign flips between halves = noise-like). Worst run -23.8 -> -20.8 / -26.9 -> -23.0.
  - asklow arm: qc1 TRAIN +149.9 -> +133.6, TEST +137.1 -> +138.3 (flat); qc .25 +96.8/+65.7 -> +78.9/+72.3 (mixed). worst -9.6 -> -17.5 (qc1) = worse tail.
## Verdict
Game cap: reject (hurts the winner arm). Ladder cap: no consistent gain, LOW priority, optional only for plain active_only; do not attach to asklow arm.
