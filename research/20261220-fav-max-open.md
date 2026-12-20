# fav_max_open: cap simultaneously open favourite positions (cut x_fav loss tail)
Priority 3 (risk control for x_fav80/85/90, which hold to resolution; one bad evening of correlated reversals is the loss tail). Status: UNTESTED. Related but different from fav-event-cap (per event) and fav-loss-equalized-size (per position).
## Why
x_fav arms have few fills per run (0-6) but each is a binary hold; several favourites on the same night (same sport, same slate) are weakly correlated through nothing mechanical, so a cap mostly lowers variance, not mean. NBA research (Williams College paper, "Calibration and Comeback Risk in NBA In-Game Win-Probability Models", found via search, snippet only): comeback odds are driven mainly by pre-game team quality, so a pre-game underdog that becomes the in-game favourite is the riskiest entry; no Polymarket-US evidence found. Unverified.
## Spec (Analyst; engine param, default OFF; judged on existing rec/ via replay)
- `fav_max_open` default 0 (off). In _fav entry: skip a new entry if count of open (unresolved) fav positions >= fav_max_open. Grid {2,4,6} on x_fav80/85/90.
- Optional second knob `fav_pregame_floor` default 0: skip if the first recorded bid of the side in this run (or earliest in rec) was < floor {0.35,0.45} (i.e. the side was a pre-game underdog / comeback entry). Needs only first 'b' row per slug.
- Report: P&L, worst run, std of per-run P&L, number of fills dropped, per arm; paired vs uncapped. Do not judge on total P&L alone (n of fills ~28).
## Expected effect
~0 mean, lower worst-run loss. The pregame_floor part tests whether comeback-entries are worse than steady-favourite entries; needs >=15 games per bucket to say anything, otherwise report as inconclusive.
## Risks
Tiny n; lookahead only if floor uses data after entry (use only rows before entry time).
