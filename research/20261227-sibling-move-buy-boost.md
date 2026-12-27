# Sibling-move BUY size boost (inverse of the falsified pause) - LOW priority, probably not robust
## Idea
Pass-40 pause test showed fills made shortly after a sibling-market repricing carry most of the profit. Test the inverse: scale BUY qty up right after a sibling move. Mechanism hypothesis only: overreaction to news corrected within minutes (https://arxiv.org/pdf/2108.00821 snippet; Angelini et al. Betfair). Not verified for Polymarket US.
## Spec (Analyst, ~25 lines; prototype in research/20261222-scripts/pass40_sibboost_proto.py)
- sib_move_th default 0 (off); try .02/.04. sib_win_s 60. sib_boost_s 120 (try 300). sib_boost_mult default 1.0; try {1.5, 2.0}.
- Game key = slug tokens[1:4] + date. If another market of the key moved mid >= th in sib_win_s, multiply BUY qty by mult for sib_boost_s; max_pos_usd still applies.
- Needs: b rows only (have).
## Own result (53 files, qc 1 / .25)
- x_ao_sz2 mult 1.5: qc1 TRAIN 166->134, TEST 150->162 (thirds -1/+118/+179), qc.25 TRAIN 116->91, TEST 107->119, worst -13.5->-15.2. mult 2: TEST 187-193 but TRAIN 72/41, worst -22.
- active_only mult 1.5: qc1 TEST 57->112 TRAIN flat; qc.25 TEST 43->35 (no gain).
- champion mult 1.5/2: qc1 TEST 52->105/127, TRAIN ~flat/down; qc.25 mixed (TEST 6..32 vs 20).
## Verdict
Upside only, TRAIN not improved, worst run gets worse, qc-dependent, not a loss cut. Run only as an x_ arm if the Analyst wants a forward test; expect rejection on TRAIN. Selection risk: 4 variants x 3 arms x 2 qc on same files.
