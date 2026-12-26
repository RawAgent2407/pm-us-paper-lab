# Spread-rank top-K quote cap (aimed at active_only / x_ao_sz2 worst run and fee drag)
Pass 38, 2026-12-26. Priority: MEDIUM-HIGH for active_only family (cheap, one param, many fewer fills), LOW for champion.
## Idea
Only BUY in the K markets with the widest current spread among all markets seen this run (ranked each snapshot). The wide-spread markets are where a maker join earns the most per fill and where fee p(1-p) is least dominant; the ~94% of active_only fills in narrow-spread markets are mostly dust with fees and tail risk. This is NOT the earlier `max_open_mkts` count cap (pass 20261221): that limited how many markets, this ranks by spread.
## Sources
No new verified web source. Mechanism is a hypothesis from the market-making literature (spread capture vs adverse selection; Bartlett & O'Hara Kalshi, SSRN, cited in earlier passes, snippet only, not Polymarket US). Docs host docs.polymarket.com is not reachable from this sandbox (needs to be allowed); fee/rebate US figures remain unverified (see 20261217-fee-schedule-update.md).
## Spec
- Param `rank_k` (default 0 = off). Keep `SPR[slug] = ask - bid` from each snapshot; drop entries not updated for 300 s (my replay did NOT expire them: add this, it is a deviation to test). On each strategy() call for slug S: if rank_k > 0 and S is not among the rank_k largest SPR values, return no BUY_LONG orders (sells/exit untouched; ties keep S). Try rank_k in {6, 10, 15}.
- Data: only bid/ask already in rec/.
- Apply as separate arms: active_only + rank_k 6, x_ao_sz2 + rank_k 15, champion + rank_k 6.
## Own replay (53 rec files, halves by file, halting 30 s tick, NO CIs; script research/20261222-scripts/pass38_proto.py, pass38b_proto.py + pass38*_*.txt)
- active_only qc1: base TRAIN +87.1 / TEST +63.8, thirds -5.9/+51.5/+105.3, worst -20.2, fills 18173, fees 37.0 -> rank 6: +86.3/+69.9, thirds +49.3/+42.7/+64.2, worst -9.7, fills 1154, fees 2.9. rank 10: +52.6/+71.8; rank 15: +55.1/+192.7 (thirds -18.9/+96/+171). qc .25: rank 6 +59.3/+66.2 worst -8.0; rank 10 -9.0/+62.3; rank 15 +36.3/+158.2.
- x_ao_sz2 qc1 (base +165.8/+155.2, worst -13.5): rank 6 identical to active_only rank 6 (sizing lever becomes moot at wide spreads); rank 15 +66.0/+161.0, worst -9.7. So it CUTS TRAIN P&L ~60% for x_ao_sz2 at rank 6/15; keep only if the Manager values worst run/fees over total.
- champion qc1 (base +29.6/-14.3, worst -10.1, fees 22.0): rank 3 +27.0/-5.5, worst -2.3, fills 131 (too few); rank 6 +32.8/-7.8, fees 4.7; qc .25 rank 6 +16.1/-4.5 worst -8.2. Trims the champion loss, does not make it positive.
## Risks
Non-monotone in K (rank 10 worse than 6 and 15 on active_only TRAIN) = noise/selection among 3 values on the same files; 1154 fills over 53 runs is a small sample; P&L may be concentrated in few markets (run ex-top-3 and event bootstrap before trusting). My SPR never expired stale entries, so a dead wide-spread market can occupy a slot: expiry may change results either way. Replay queue model cannot see depth.
## Expected effect
active_only: similar P&L, worst run -20 -> ~-10, fees -90%, all thirds positive at qc1. x_ao_sz2: lower P&L, lower worst run: only as a risk variant. Reject if ex-top-3 markets turn negative or expiry kills the effect.
