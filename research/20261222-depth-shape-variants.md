# Depth shape variants: vol-scaled depth and two-level ladder (LOW priority; not better than fixed 0.05 in prototype)
Idea: Avellaneda-Stoikov style reservation distance proportional to volatility (logit-space adaptations exist: polymarket-kernel https://docs.rs/crate/polymarket-kernel/0.1.0 , Tartu thesis https://dspace.ut.ee/items/b6ff7a3f-17e4-4009-86f6-899560034b3a , "Optimal Market Making in Prediction Markets" https://arxiv.org/pdf/2607.17991 - snippets only, not verified for Polymarket US; profit claims unverified). Blog/open-source MMs (poly-maker https://github.com/itgoyo/poly-maker) say plain MM is unprofitable now.
## Spec
- `depth_vol_k` (default 0 = off), `depth_min`, `depth_max`: depth = clip(depth_vol_k * ema, depth_min, depth_max), ema = EWMA(alpha .1) of |mid change| per book snapshot per market (state in the wrapper/Engine; no look-ahead).
- Ladder: `depth_lad` = [d1,d2], each leg half of order_usd (max_pos still binds on total).
## Measured (base, 36 files, 18/18, qc 1 / .25 / 0; no CIs)
- vol (k, min, max): (5,.02,.07) +25/+72, +24/+64 (qc .25), +14/+44 (qc 0), thirds +24/+55/+18; (10,..) +8/+105, +7/+58, +2/+38; (20,..) +6/+74, +7/+68. Calibration note: per-snapshot ema is ~0.001-0.005, so k>=50 saturates at depth_max (my first runs, identical outputs, effectively fixed 0.05).
- ladder (.01,.03): +18/+96 qc1 but +7/+80 at qc .25, 8494 fills; (.02,.04): +12/+74, +2/+72.
- Not better than fixed 0.05 (+27/+118) and adds parameters. Run only after x_depth05 passes, as a robustness check; vol(5,.02,.07) is the only cell whose TRAIN holds at qc 0 (+14).
## Expected effect
Smaller TRAIN-TEST gap than fixed depth if volatility regime shifts; otherwise nothing. Risk: tuning noise (3 k values x 2 shapes on 36 files).
