# Late-game carry (buy 0.95-0.99 in-game, hold to redeem) - 2026-12-20 20:40 run, 28 rec files, no new data
Script 20261220e-late-carry.py. Same method as calibration (inferred outcomes, first-passage entry, unit=game, taker fee, train older 60%/test newer 40%, bootstrap 90%).
- 0.95-0.97: +0.034 [.011,.046] n44; +1c slip +0.024; test n19 +0.009 (slip).
- 0.97-0.99: +0.016 [-.006,.027]; with slip +0.006 CI incl 0; test negative (-0.010).
- 0 losing games in 47, but upside is 1-5c/share, so ONE upset (-0.96) wipes ~40 wins; rule-of-three loss rate bound <=6% = break-even. Test half barely positive.
Verdict: REJECTED as separate arm (edge <= fee+slip noise, tail-risk dominated, capital lock). Already covered by x_fav90 behaviour. No spec.
Rerun of 20261220b on same data: identical (0.7-0.9 n41 older +0.177, newer +0.102 [.02,.18]); no new resolved games since 16:40.
