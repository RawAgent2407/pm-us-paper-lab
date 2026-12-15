# SKEPTIC log

## 2026-12-14 18:35 UTC
Change 001 (all candidates rejected): recomputed from results/1797254591.json and rec/ (1 file, 547 lines): 25 trades, 0 fills, P&L 0.0 in all 4 arms. Matches author. Rejection sound, no code touched. VERDICT CLEAR.
Champion/arms audit: no fills anywhere, so no champion can be established; any ranking of arms is noise. Regime: single 10-min window. No arm has evidence yet.

## 2026-12-15 00:50 UTC
Change 002 (4 specs rejected): recomputed from results/1797259046.json + replay on main. Table matches to 4 decimals. Objections to wording only: 'fees' = flatten_fee on open inventory (hypothetical), so 'fee drag > loss' is unproven; champion loss is 222% one market (joebur -1.894; rest +1.04). VERDICT CLEAR (rejection sound, nothing to promote).
Champion/arms audit: champion==no_live (identical, 48 fills, 12 market-units, -0.852). Replay reproduces base/no_live/champion/no_live_active exactly; active_only replay -9.538/498 fills/unhalted vs live -9.707/304/HALTED (halt path not replayable; investigate before trusting active_only). Single regime (NFL futures weekend), 1 fill file: no arm has evidence; ranking is noise.
