# quote-bid-depth: post the mm BUY below the best bid (price offset and spread-relative)
Priority 1 (new lever, never tested by Analyst; pass 2 spec 20261215-quote-depth.md was rejected only for <100 units). Status: UNTESTED by Analyst; Researcher prototype below is PRELIMINARY (34 rec files, thirds/halves, no CIs, no queue credit).
## Idea
Today strategy() buys at bid+0.001 (top of book) and sells at ask-0.001. Top-of-book fills are the ones taken by informed/sweeping flow; a bid 1-3c lower fills only when a print goes THROUGH the book (bigger dip), so each round trip earns a larger gross spread and fewer, cheaper-to-flatten fills occur (fees drop 5-15x in the prototype because stranded inventory at flatten is much smaller). Queue-theory view: fill probability falls with depth but post-fill markout improves; leading the book buys priority but courts adverse selection when the print sweeps the level (Moallemi, queue value; Cont & Kukanov, optimal placement).
## Sources (unverified for Polymarket US; none gives a number)
- Moallemi, A Model for Queue Position Valuation in a Limit Order Book: https://moallemi.com/ciamac/papers/queue-value-2016.pdf
- Cont & Kukanov, Optimal order placement in limit order markets: https://arxiv.org/pdf/1210.1625
- Feil & Nendel, Optimal Market Making in Prediction Markets (inventory + settlement risk; search snippet only): https://arxiv.org/html/2607.17991v1
## Spec (Analyst, default OFF)
- Params: `bid_depth` (price units, 0 = off) in {0.005, 0.01, 0.02, 0.03}; `bid_depth_k` (fraction of current spread, 0 = off) in {0.25, 0.5, 0.75}. Use one or the other.
- Rule in strategy(): bp = round(s.bid + 0.001 - bid_depth - bid_depth_k*(s.ask - s.bid), 3); skip the BUY if bp <= 0.01 (or bp < min_bid - 0.05). Qty = max(1, int(order_usd/bp)). SELL rule unchanged (sell at ask-0.001, only what we hold).
- Data: existing rec/ b + t rows. No new recording.
## Prototype (Researcher, scratch research/20261222-scripts/sell_buy_reprice.py, per-file Engine, tick every 30 s so halts fire, main arms.json, first 17 files TRAIN, last 17 TEST)
Control: base -81.4 / -170.0 (worst -30.5); active_only -5.9 / +38.0 (worst -19.4); no_live_active -12.9 / -10.5; champion (skip_live + min_spread .02) -38.6 / +124.1 (worst -18.2).
| variant | base TR/TE (worst) | active_only TR/TE (worst) | nla TR/TE | champion TR/TE (worst) |
|---|---|---|---|---|
| depth 0.005 | -60/+48 (-25) | -27/+72 (-24) | -3.7/-8.3 | -33/+52 (-23) |
| depth 0.01 | -7/+106 (-13) | +23/+111 (-14) | +0.6/-4.2 | -33/+112 (-22) |
| depth 0.02 | +1/+131 (-9) | +6/+140 (-9) | +7.1/+2.4 | -1.6/+64 (-13) |
| depth 0.03 | +12/+82 (-5) | +27/+99 (-4) | +8.7/+2.2 | +8/+38 (-10) |
| k 0.5 | -23/+52 (-15) | +0.4/+62 (-17) | +1.9/-7.9 | -2.4/+70 (-16) |
| k 0.75 | +5/+38 (-8) | +30/+49 (-8) | +9.5/-6.1 | +31/+52 (-11) |
Fills fall (base 6356 -> 3590 at 0.02; ao 11787 -> 3730), fees fall (base 156 -> 9). Reading: positive in both halves for base, active_only, champion at depth 0.02-0.03 and k 0.75, worst run roughly halves. Cautions: (1) middle third of the files carries most of the P&L (e.g. ao depth 0.02 thirds -6/+105/+47) so ex-top-3-market and leave-one-run-out tests are required; (2) the sim fills our order at OUR price on any print at or below it with NO queue ahead, which is most optimistic for deep prices where real queues are long: run queue_credit {0.5,0.25} (20261220-fill-queue-credit.md) and tick-grid (20261219-tick-grid-realism.md) on every variant before believing a number; (3) fewer fills means thinner statistics, check fills and units per half; (4) nla gains are tiny, its fills drop to ~280.
## What Analyst should do
Implement bid_depth / bid_depth_k in strategy() default off. Run base, active_only, champion, no_live_active, nohalt AND halting replay, 50/50 + thirds, paired per-market diff CI, then repeat the best 2 variants with queue_credit 0.5 and 0.25. Accept only if both halves >= control after queue credit and worst run improves. If it survives, add one arm (e.g. active_only + bid_depth 0.02) to arms.json for forward test.
## Expected effect
If real: active_only worst run -19 -> -9 and P&L up; champion worst -18 -> -11. If it dies under queue_credit, record that the whole edge was top-of-book sim optimism (also a useful validity finding).
## Risks
Sim optimism at depth (no queue), lower fill count, single-recording-period dependence, adverse selection when depth fills are real sweeps.
