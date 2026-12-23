# Fee-normalised spread size (feesz) and spread-scaled position cap (capsp): variants, mostly weak
Researcher pass 26, 2026-12-23. PAPER ONLY. Own replay, NO CIs, 39 files, same harness (pass26_proto.py, pass26b_proto.py, outputs pass26_output.txt, pass26b_output.txt).

## Ideas
(a) feesz K: clip *= min(1, spread / (K * 0.0695 * p(1-p))): spread threshold in fee units so the minimum spread is tighter near the extremes (fee p(1-p) small) and wider near 0.5. Related to the handbook idea (arXiv 2510.15205) that probability-space spreads compress near 0/1. Source unverified for Polymarket US.
(b) capsp s0: max_pos_usd *= min(1, spread/s0): stops STACKING inventory in narrow-spread markets (aimed at active_only's single-game stacking, cf. game-cap 047 rejected).
## Spec (only if the Analyst has spare slots; defaults off)
- `spread_size_fee_k` (0 = off): replace s0 above by K*theta*p(1-p), K in {2, 3, 4.5}. `cap_spread_s0` (0 = off): scale max_pos_usd as above, s0 in {0.03, 0.05}.
## Numbers (qc 1 TRAIN/TEST)
- champion (skip_live+ms .02, control +15.3/+13.7, thirds +15.5/+14.1/-0.6): feesz 3 +18.0/+19.9 (last third +3.9), K=4.5 +19.0/+20.3; capsp .05 +18.7/+20.7. Same size of gain as x_sprsz05, i.e. it is the same lever.
- active_only (control +42/-42): feesz 2 +33/-20, 3 +11/-7, 4.5 +4/+2 (all worse in TRAIN, TEST negative at qc .25); capsp 0.05 +35/-45 = no help. base: feesz 4.5 +19/-27, capsp inert. => do NOT use for active_only/base; quad-size-drop (20261223-quad-size-drop-dust.md) is the better lever there.
## Risks
Same selection/no-CI caveats; feesz changes clip near extremes in ways the sim may over-credit (tiny prices -> many shares). Priority low; skip unless quad-size is rejected.
## WARNING (not a spec)
Live-included champion (main arms.json now champion = {min_spread 0.02}) is a DIFFERENT arm from skip_live+ms .02: my halting replay gives TRAIN -3.8 / TEST +75.4, thirds -31.7/+154.1/-50.7, worst -18.2 (3-4x the fills, 4233) vs +15.3/+13.7, worst -10.1 for the skip_live version. See INDEX note.
