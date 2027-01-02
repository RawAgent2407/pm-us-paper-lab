# Price-bucket P&L diagnostic (report-only; tests "reverse favourite-longshot" on our own fills)
Date 2027-01-02, pass 67. Not replayed by Researcher. No new trading lever.

## Idea / sources (all preprints, snippets only, could not fetch; UNVERIFIED)
- arXiv 2609.12878 (FLB on Polymarket), arXiv 2612.15568 (766M Polymarket trades: reverse FLB when counting contracts equally, driven by thin sports markets; liquid categories calibrated), arXiv 2607.14430 (sports prices/parlays bias), UCD "Makers and Takers" on Kalshi (longshots lose, favourites slightly positive, stronger for takers than makers).
- Sources disagree on sign for sports; none gives live-maker returns by bucket.

## Why here
Our x_fav* arms assume favourites are underpriced; active_only/base quote both sides. If thin sports markets have reverse FLB, cheap-side (<0.20) BUY fills should lose more than 0.80+ fills. Our fills are makers, so the taker-heavy effect is weaker.

## Spec (report-only, default off)
Param `report_px_buckets` = [0,.1,.2,.35,.5,.65,.8,.9,1]. For each arm, each BUY fill: bucket by fill price; attribute realized+marked P&L (after fees) to bucket; output per-arm table: fills, cost, pnl, pnl/cost, and pnl ex top market. Use all rec/ files (skip truncated rec/1797504921.jsonl.gz), TRAIN/TEST halves shown separately.
Decision rule (pre-registered): only if one bucket is negative in BOTH halves, ex-top-market, with >=30 fills in each half, propose `min_buy_px_sports` = that bucket's upper edge as a follow-up spec. Otherwise close. Expected P&L effect: none directly; avoids another blind lever.
Risk: buckets x halves x arms = multiple comparisons; that is why the rule demands both halves and n>=30.
