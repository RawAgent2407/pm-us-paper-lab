# Fresh-low BUY skip (`newlow_win_s`): do not post a BUY while the bid is at its W-second low
Pass 41, 2026-12-27. Status: POSITIVE-ISH, not proven. Own replay, 56 rec files (1797504921 truncated, read until EOF), halving by file, halting 30 s tick, qc 1.0 and .25, 6 variants x 3 arms on the same files = selection risk. Scripts: 20261222-scripts/pass41_proto.py, pass41_paired.py, outputs pass41_*.txt.
## Idea
The run-55 loss (aec-cfb-vir-nw, -14.6 of active_only's -16.2) was a live game whose bid made new lows again and again (0.375, 0.275, 0.21, 0.165) while we kept bidding, then went 0.39 -> 0.055 -> 0.005. This is NOT the pass-31 shock pause (size of move) or no-avg-down (own cost): it is a pure price-structure rule, "no BUY at a fresh W-second low; wait for the first uptick". Mechanism is hypothesis only (stale resting bid in a falling book; Bartlett & O'Hara Kalshi adverse selection, https://conference.nber.org/conf_papers/f243677.pdf, snippet-level, not Polymarket US).
## Spec (Analyst; ~8 lines in strategy()/allowed)
- `newlow_win_s` default 0 (off); try 300, 900. `newlow_tol` default 0 (try 0.005).
- Keep per-market deque of (t, bid) for the window (Engine already keeps mids; add bid). If `s.bid <= min(bid over last W s) + tol` -> `allowed=False` for BUYS this tick (exits unchanged, same as the existing not-allowed path).
- Needs only b rows in rec/. Arms: champion, active_only, no_live_active.
## Own result (TRAIN / TEST totals, qc 1.0 | qc .25)
- champion: base 122/37 | 72/-9; W300 104/77 | 88/39; W900 117/94 | 86/46; W900+tol.005 107/87 | 71/45. Thirds qc1 base +1/+85/+73 -> W900 +24/+63/+124.
- active_only: base 85/31 | 34/19; W300 105/96 | 68/43; W900 86/54 | 37/34; W900+tol 129/61 | 30/17 (tol hurts at qc .25).
- Paired per-file (W300): active_only qc1 +85, 32 files up / 22 down, boot95 [+17,+158]; qc.25 +58 [-12,+126]; champion qc1 +21 [-89,+126] (top-3 files = 214% of gain); qc.25 +64 [-41,+153].
- Worst single run barely moves (-20.8 -> -20.5 qc1; active_only qc.25 -21.7 -> -14.0; champion slightly worse). So this lifts P&L, it does NOT cut the tail the way the run-55 story suggests.
## Risks
Fills RISE 15-45% (freed inventory / re-quote path effect, same artefact class as pass 29 buy_ttl), W300 vs W900 not monotone, only the active_only qc1 CI excludes 0, pass 38 found long-window drawdown gates NEGATIVE (edge is buying drops) - this one differs only by waiting for the first uptick. Expect the Analyst to demand a forward test as an x_ arm.
## Priority: MEDIUM. Run as `x_ao_newlow300` (active_only + newlow_win_s 300) forward arm; judge on paired per-file diff, not totals.
