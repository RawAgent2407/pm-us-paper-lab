# dip / fav: skip games where BOTH sides have already been favourites (lead-flip filter)
Status: spec (pass 19). Aimed at: loss tail of x_fav_dip, x_fav80/85/90 (the only leak = a favourite that collapses).

## Idea
x_fav_dip buys a side that peaked >=0.85 in-game and now sits at 0.70-0.85. If the OPPOSITE side also peaked high earlier in the same game, the game has already flipped once (or is a high-volatility game); a second flip is the loss case. Engine.pk already tracks both sides' in-game peak mid (keys slug and slug#NO), so no new data is needed.

## Own measurement (descriptive, NOT a result; 31 rec files, first dip entry per key, aec- only, ask+0.005, n=42 resolved)
Losers (3): opposite-side peak = 0.85, 0.92, 0.40. Winners (39): opposite peak ranges 0.15-0.84; 3 winners have opposite peak 0.80-0.84; none >=0.85.
=> rule "skip if opp_pk >= 0.85" removes 2 of 3 losers and 0 winners in this sample. n=2 removed losers is far too small to call an edge; it is a hypothesis with a clean mechanism (both-ways-volatile game), threshold 0.85 chosen after seeing data (snooping risk: judge only on the {0.70,0.80,0.85} grid, TRAIN first, both halves must agree).
Sources: Angelini et al. (underreaction/overreaction after surprising in-play events) https://cris.unibo.it/retrieve/8c5e3d3d-d36f-4279-b566-da91767d1a5c/information_efficiency_angelini_de_angelis_singleton.pdf ; search snippet only, unverified for Polymarket US, no source gives a reversal rate by lead-flip count.

## Spec
Parameter: `fav_opp_pk_max` (default 1.0 = off). In Bot._fav entry test (any fav arm, dip or not) add: `s.pk.get(opposite_key, 0) < c["fav_opp_pk_max"]`, where opposite_key = slug+"#NO" for the YES key and slug for the NO key. pk is in-game only (now>=ev), so no look-ahead; use the pk value BEFORE including the current snap if the Analyst wants strictness.
Grid: fav_opp_pk_max in {0.70, 0.80, 0.85} on x_fav_dip, x_fav80, x_fav85, x_fav90. Controls = same arms with 1.0.
Needs: rec 'b' rows + meta (already there). Replay each file with fresh engine, 50/50 by file, TRAIN-pick.
Expected effect: fewer fills (maybe -5..-15%), loss tail cut, P&L +1..+5 per 40 games if the 2 removed losers are real; if it removes winners or the TEST sign differs from TRAIN, REJECT. Judge worst run, losers removed vs winners removed (count), paired CI per file; do not tune on TEST.
Risks: n of losers is 3; any gain is 1-2 games. Needs >=60 fresh games to confirm. Rare-event filter => likely inert on x_fav90.
