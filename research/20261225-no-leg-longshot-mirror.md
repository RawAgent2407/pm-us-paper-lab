# NO-leg mirror quote in longshot markets (long-only, no engine negative inventory)
Pass 34. Status: PROTOTYPED on own replay (positive on x_ao_sz2, ~null on champion). Priority 1.
## Idea
Favourite-longshot / YES-overbetting: takers overpay for low-probability YES, makers lose less (Burgi/Deng/Whelan, CEPR DP20631; Bartlett & O'Hara 2026 SSRN, Kalshi, not Polymarket US; snippets only, NOT verified for Polymarket US; blog/Twitter profit claims ignored). Pass-15 short-longshot spec needed negative inventory. Cheaper equivalent: treat `slug#NO` as its own long-only market with synthetic book bid_no = 1-ask, ask_no = 1-bid, NO print = 1-p. Buying NO at bid_no+0.001 == selling YES at ask-0.001. Engine already supports `#NO` keys (fav mode, Paper.last_bid).
## Spec
- Param `no_leg_max_ask=0.0` (0 = off; try {0.2, 0.3}); `no_leg_yes=1` (0 = arm quotes ONLY the NO leg).
- Rule: in Engine.snap, if no_leg_max_ask>0 and sn.ask <= no_leg_max_ask: also call the same strategy() with Snap(slug+"#NO", round(1-ask,4), round(1-bid,4)), same cfg (min_spread, size, order_usd, max_pos_usd, allowed()), and in Engine.trade also feed trade(slug+"#NO", round(1-p,4), q). meta[slug+"#NO"]=meta[slug]. Note min_bid/max_bid then apply to NO prices (0.10-0.90 => NO leg only trades YES ask 0.10..0.90 band mirrored; so YES ask <=0.3 means NO bid >=0.70 and the 0.90 cap blocks the deepest longshots - intended).
- Exits unchanged (sell NO at ask_no-0.001 = buy YES at bid+0.001). Settlement mark: last bid of the NO key (already supported).
- Arms to add: `x_ao_sz2_no30` = x_ao_sz2 + no_leg_max_ask 0.3, no_leg_yes 0 (separate, diversifying); optional `..._no20`.
## Own replay (48 rec files, halting 30 s tick, qc 1.0 and .25, scripts research/20261222-scripts/pass34_noleg_proto.py, pass34_noleg_audit.py, pass34_*.txt)
x_ao_sz2 NO-leg ONLY (_nohi 0.3): total +95.5 (qc1) / +89.0 (qc .25); TRAIN +25.8 / TEST +69.6; thirds +14.7/+29.8/+51.0 (all positive); worst run -0.4 (YES leg worst -13.5); fees 2.7; 2785 fills. 90 of 122 markets positive; top market +33.8, ex-top5 markets +47.5; event bootstrap 90% CI [+50.7,+160.8] (qc1), [+48.2,+148.0] (qc .25); ex-top3 events +53.6. 31/48 runs positive. NO-leg 0.2 variant: +44.3, CI [+25.6,+69.8].
Adding NO leg ON TOP of YES leg: 0.3 total 189 (< 233 alone, TEST down), 0.2 total 237 (flat) = no gain stacked; stand-alone arm is the point. Champion NO-only: +1.6 (null); champion YES+NO: worse (+3.8 vs +22.6). Full symmetric (nohi 1.0) on x_ao_sz2 +361 with 26k fills (dust-count inflation; treat as untrusted).
## Risks (be honest)
- Selection: ~6 variants x 2 arms on the same 48 files. Venue may not have a NO book with the mirrored depth; fills assume prints at 1-p hit our NO bid like YES prints do. YES and NO legs held together form a complete set (fine, pays 1) but the engine marks each at bid.
- Edge may be only mark-to-market drift and tick-grid effects of the longshot YES ask, not settlement bias. Check qc .25 held (it did).
## Judge
Ship arm only if live-paper NO-leg fills >=100 and P&L>0 with ex-top-3 events >0. Do not promote on replay alone. Expected: small positive (~+0.5..2 per run), much lower variance than YES leg.
