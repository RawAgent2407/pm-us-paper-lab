# 20261216 quote only when spread exceeds adverse move (hypothesis b)  VERDICT: SURVIVES (optimistic upper bound) -> forward-test, no code
Method: treat every inferred sell-aggressor print as a fill of a resting bid at last bid (buy at b, mark at mid[t+300s]); buy-aggressor prints as fills of an ask. P&L per fill = (mid_h - b) or (a - mid_h), makers assumed fee-free (bot assumption), exit at mid (no exit fee). Per-unit means, bootstrap 90% CI over (file,market) units.
Maker markout by min spread at fill time (cents, h=300s):
| min spread | train units/fills | train mean [CI] | test units/fills | test mean [CI] |
| 0.015 | 139/2991 | +1.83 [1.31,2.47] | 105/674 | +1.82 [1.26,2.46] |
| 0.02 | 123/2338 | +2.05 [1.45,2.74] | 91/584 | +1.94 [1.29,2.64] |
| 0.03 | 85/967 | +2.78 [1.92,3.75] | 52/368 | +3.68 [2.42,4.86] |
| 0.04 | 57/455 | +3.88 [2.62,5.34] | 33/246 | +5.43 [3.65,7.28] |
Spread < 0.015 (the bulk: 50k fills, 378 units): mean -0.89c [-1.10,-0.70] -> quoting 1c-wide books loses to adverse drift (half-spread is only 0.35c). Replicates train->test; monotone in spread.
Caveats (why it is only an upper bound): (1) assumes we get filled on every print at the touch (queue/priority ignored; wide spreads are the thinnest books so fills are rarer); (2) exit at mid not realised; the bot's flatten pays taker fee 0.0695*p(1-p) (~1.7c at p=.5!) so exit-by-flatten could consume the edge, only hold-to-resolution/ inventory-limited quoting avoids it; (3) 5.6h x 7 runs.
Spec for ANALYST (arm only, already a CFG param, zero code): sweep `min_spread` in {0.015, 0.02, 0.03} vs base 0.008 as arms; accept if paired per-market diff vs champion CI90 > 0 on >=100 units and fees counted. Prediction: fewer fills, higher gross/fill. Overlaps research 20261214-favourite-band (min_spread sweep) - this note provides the supporting markout evidence.
