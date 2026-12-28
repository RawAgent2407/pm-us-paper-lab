# 2026-12-28 c: active_only market-selection persistence + concentration (script 20261228c-ao-persist.py)
Data: 60 rec files, 59 forward runs, 60/40 run split, unit=market, no new resolved games.
Persistence: 0 aec/tsc markets appear in both halves (each game is a one-off) -> per-market selection (family f) is UNTESTABLE; only prefix/sport-level filters can be tested.
Concentration (test 40%): best = aec-boxing-jakpau-ceddou +78.0, aec-nfl-gb-chi +43.6, hou-phi +20.5; worst = aec-nba-gs-lac -14.9, aec-cfb-vir-nw -14.6, asc-cfb-minnst-ucf -12.3, asc-nfl-sf-kc -11.8.
Verdict: winners are outlier-driven (one boxing market > sum of the next two). Treat active_only profit as unproven; cfb (2 of 5 worst) agrees with the 20261228b cfb flag but remains n-tiny. No new spec; queue unchanged (#1 quote_prefix_allow, which cuts losses not adds edge).
