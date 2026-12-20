# Activity-gate threshold sweep (min_recent_trades / window_min)
Idea: active_only = base + min_recent_trades=3 (window_min=30). It is the only arm with positive pooled P&L (+72 on 23 runs) yet the threshold 3/30min was never swept (grep of changes/ shows only 3 vs champion). Activity is a proxy for "live game, two-sided flow"; the right dial may be different, and the win may be fragile to it.
Sources: none new (web search this pass found nothing specific on live-sports quote policy; Bartlett & O'Hara NBER f243677 on informed flow in single-name markets, already cited; blog claims unverified).
Why it might work: more trades in a short window = more fills at touch and less stale-quote risk; fewer = looser. Robust plateau across neighbours is the real test; a spike at 3 means luck.
Risks: 2-3 live games drive the gain; sweep may just re-pick outliers. Judge only on TEST half, ex-top-3 markets, and require the neighbours of the chosen value to also be positive.
SPEC (Analyst, offline replay on rec/, 50/50 by run):
- params: min_recent_trades (default 0=off; active_only uses 3), window_min (default 30). No new code.
- grid: (mrt,window) in {(2,30),(3,30),(5,30),(8,30),(3,10),(3,60),(5,60),(10,60)} on base AND active_only-with-skip_live variants.
- accept only if TEST paired vs active_only CI90 excludes 0 or the plateau (>=3 adjacent cells all >= active_only TEST) holds, AND worst run not worse.
Needs from rec/: trade prints timestamps per market (present). Expected effect: +-$10-30 on 23 runs; most likely "3/30 is on a plateau", which is itself useful (validates the champion).
