# NEGATIVE: pause BUYs in a game's sibling markets after one market moves (completes untested pass-19 spec "sibling-leadlag-pull")
Priority: do NOT implement. Aimed at cutting losses of active_only / x_ao_sz2 / champion; it cuts the winners instead.
## Idea / sources
Spread/total/props books of one game lag the moneyline after a score, so resting bids get picked off. Sources (snippets only, none Polymarket US): Angelini/De Angelis/Singleton Betfair in-play (https://cris.unibo.it/retrieve/8c5e3d3d-d36f-4279-b566-da91767d1a5c/information_efficiency_angelini_de_angelis_singleton.pdf), https://arxiv.org/pdf/2108.00821 (reaction to news in live betting: over/under-reaction corrected within minutes). Nothing found on cross-book lead-lag.
## Spec tested (own replay)
Params sib_move_th (0=off), sib_win_s, sib_pause_s. Game key = slug tokens[1:4] + first YYYY-MM-DD. If any market of the key moved mid >= th within sib_win_s, no new BUYs in the OTHER markets of that key for sib_pause_s (exits allowed).
## Result (53 rec files, TRAIN/TEST by file halves, same engine, qc = at-price print credit)
- x_ao_sz2 th .02 win 60 pause 120: qc1 TRAIN +166->+87, TEST +150->+43; qc .25 +116/+107 -> +46/+37. Worst run -13.5 -> -9.9 but total roughly halved.
- active_only th .02/.04: TEST +57 -> -16/-9 (qc1), +43 -> -62/-50 (qc .25).
- champion (current arms.json, min_spread .02): TRAIN +123 -> +12..+51, TEST +52 -> -6..+13; qc .25 turns negative in all 5 variants.
- Same sign in both halves and both qc: blocked fills are the profitable ones (profit comes from buying right after a repricing). Consistent with pass 38 negative (drawdown gates) and pass 31 (symmetric shock pause).
## Verdict
Falsified. Closes the sibling lead-lag idea for BUY pausing. Caveat: no confidence intervals, ~5 variants/arm on same files.
Script: research/20261222-scripts/pass40_sibling_proto.py (+ pass40_sib_*.txt).
