# Run 78: 3169 fills in one market - per-market fill-count cap as variance cut (fill_cap_mkt)
Pass 62. Run 78 active_only +630 = 101% one market aec-nfl-bal-cin (3169 fills, 44k shares round-tripped, price 0.40->0.12 live). Sign is luck-neutral: the same churn on the wrong side is how the -7..-15 cfb tails happen. A cap bounds BOTH tails; it is a loss cut for active_only/x_fav*.
- Param: max_fills_mkt, default 0 (off). Rule: once a market has >= N fills for an arm in a run, stop quoting it for that arm (existing pos may still exit). Try N in {100, 300, 1000}.
- Needs: existing fill log only. Replay on 77 files; judge by worst run and ex-top-market P&L, NOT total (total will drop ~630 by construction on run 78).
- Expected: worst-run loss down for active_only (cfb tails had 20-100+ fills, so N=100 may cut them; verify), total P&L down. Overlaps cfb-live-fav-fill-cap spec (fills by cost) - run both as one sweep.
- Risk: cuts the only big winners; honest outcome may be "no edge without the tail".
