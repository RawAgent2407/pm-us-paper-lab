# queue_credit validity curve, MEASURED by Researcher (pass 23) - Analyst: implement as engine option and re-run, this is the top validity gate open since pass 15
Status: Researcher prototype only (monkey-patched Paper.on_trade, script research/20261222-scripts/queue_credit_proto.py). No CIs, 36 rec files, 18/18 split by file order, halting tick 30 s, main bot.py + current arms.json (champion = skip_live + min_spread .02, x_depth03 = base + bid_depth .03).
## Rule used (crude, no sizes in rec)
Buy: print price < o.price - 0.0015 ("through") keeps full credit; print inside (o.price-0.0015, o.price] ("at our level") credits only qty*queue_credit. Sell mirrored. qc=1 reproduces current sim.
## Results (P&L USD; TRAIN / TEST; thirds; worst single run)
| arm | qc 1 | qc 0.5 | qc 0.25 | qc 0 |
|---|---|---|---|---|
| base | -87/-168; -72/-84/-99 | -89/-186 | -76/-152 | -135/-118 |
| active_only | +47/-18; -54/+127/-44 | +52/-49 | +16/-28 | -92/-29 |
| champion | +15.5/+16.0; +14/+11/+6; worst -10.1 | +9.6/+7.6 | +8.3/+4.5; third 3 -0.4 | -15.3/-1.9; all thirds <0 |
| x_depth03 | +12/+92; +14/+77/+13; worst -5.4 | +24/+75 | +12/+77 | -13/+50; -1/+28/+10 |
## Reading (honest)
- champion: +32 total shrinks to +13 at qc .25 and turns negative at qc 0. Its edge is mostly at-bid prints that real queue priority would not give us. Treat champion P&L as an UPPER bound.
- active_only: TEST negative at every qc (thirds -54/+127/-44: one third carries it). I would not weight it.
- x_depth03 keeps sign at qc 1/.5/.25/0 on TEST and in qc>=.25 on TRAIN; middle third dominates (+77 of +104). Most robust of the four, still not proven (no CI, 96-cell selection history).
- Caveat: qc partial credit counts partial fills (fill counts rise at qc<1, not a bug in P&L).
## Spec for Analyst (replace my monkey-patch with a proper option)
- BASE param `queue_credit` default 1.0 (byte-identical arms). Paper.on_trade: for BUY, `eff = qty if price < o.price-0.0015 else qty*queue_credit`; SELL mirrored; take=min(o.qty, eff, ...); consume `take/eff*qty`? Simplest: keep my version (qty reduced by take). Also apply the same haircut to Paper.on_snap book-cross fills? NO: leave (snap_fill spec 20261222 covers it).
- Grid: queue_credit {1,.5,.25,0} on base/active_only/champion/x_depth03; report pooled TRAIN/TEST, thirds, worst run, paired CI90 vs qc 1. Do not tune qc to maximize P&L; report the whole curve. Optional new arm: x_qc25 = champion + queue_credit .25 so forward data shows the haircut live.
## Expected effect on P&L
None as alpha. Prunes arms whose P&L is phantom; Manager should down-weight champion/active_only if the CI at qc .25 spans 0 (mine: champion TEST +4.5, ao -28).
## Sources
Generic: PredictionMarketBench (https://arxiv.org/html/2602.00133) maker mode uses queue behind displayed volume; Market Maker's Dilemma (https://arxiv.org/abs/2502.18625): high fill likelihood correlates with adverse post-fill return; Polymarket tennis (https://arxiv.org/pdf/2612.08019). Snippets only; nothing Polymarket-US specific verified.
