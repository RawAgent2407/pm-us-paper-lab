# Walk-forward market memory: stop re-quoting slugs that already lost us money
Priority 2 (loss cut for base/active_only; zero lookahead if built walk-forward). Status: UNTESTED.
## Observation
summary.json top_markets show the same long-dated slugs recurring as losers across runs (e.g. tec-nfl-mvp-2027-02-11-w-joebur: -1.117 in base, -1.894 in no_live, same run). Futures/season markets live for weeks, so a slug's past P&L is observable at the next run; single-game slugs expire, so only the persistent ones matter.
## Sources
No external evidence; it follows Bartlett & O'Hara style adverse-selection clustering by market (NBER conference paper, unverified for Polymarket US). Treat as an empirical question.
## Spec (Analyst; replay-only, default OFF)
- Param `mem_loss_usd` default 0 (off). Process rec files in chronological order. Keep per arm a dict slug -> cumulative realized+settled P&L from PREVIOUS runs only (never the current one). At run start, block BUY quotes in slugs with cum_pnl <= -mem_loss_usd (sells to exit still allowed). Try {0.5, 1.0, 2.0}; also `mem_min_runs` {1, 2}.
- Diagnostic first (no strategy change): across consecutive runs, corr / sign agreement of per-slug P&L for slugs present in both runs, for base and active_only; report n slugs. If sign agreement <= 55% or n < 30, REJECT.
- Judge: TEST half only (later runs), paired vs the same arm, CI90, worst run, ex-top-3. Walk-forward state must carry from TRAIN into TEST.
## Expected effect
Likely +$0-3 on base (removes repeat losers), ~0 on active_only (its markets are game-days, rarely recurring). Honest prior: null; included because it is cheap and cannot look ahead.
## Risks
Few repeat slugs; winners can also persist (blacklist only losers); survivorship of the memory dict.
