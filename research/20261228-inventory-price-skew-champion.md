# Inventory PRICE skew on the BUY quote (Avellaneda-Stoikov reservation-price shift) - champion only
Pass 45. Status: tested on own replay, 60 rec files, halves by file (30/30), halting 30 s tick, qc crude haircut, same-file selection risk, NO CIs.
## Idea / sources
Avellaneda-Stoikov: reservation price = mid - gamma*q*sigma^2*(T-t); long inventory shifts quotes DOWN so we buy less / sell sooner. Prior inv_taper (pass 23) scaled SIZE; this shifts PRICE (bid deeper when holding). Sources: https://math.nyu.edu/~avellane/HighFrequencyTrading.pdf, https://arxiv.org/pdf/2510.15205 (skew in logit space for prediction markets), https://arxiv.org/pdf/2508.20225 (adverse selection). Theory only; no Polymarket US evidence, no profit claim verified.
## Spec
- Param `inv_px_k` (default 0 = off). Try {0.5, 1, 2}.
- Rule in strategy(): after computing BUY price bp, if held>0: `bp = round(bp - inv_px_k * min(1, held*s.bid/max_pos_usd) * (s.ask - s.bid), 3)`; drop the BUY if bp <= 0.01. SELL unchanged.
- Data: only bid/ask + prints already in rec/. Script: research/20261222-scripts/pass45_proto.py (variants _ipk).
## Results (own replay, TRAIN/TEST sums, worst run)
| arm | qc | base | k=0.5 | k=1 | k=2 |
|---|---|---|---|---|---|
| champion | 1.0 | +31.0/-23.5, worst -10.1 | +40.7/-18.6, -3.3 | +38.3/-9.5, -3.3 | +37.7/-8.9, -3.3 |
| champion | .25 | +14.3/-16.4, -8.2 | +21.5/-12.9, -3.2 | +22.5/-10.7, -2.3 | +22.0/-8.8, -2.3 |
| active_only | 1.0 | +52/+31, -23.8 | +21/+30 | +57/+44 | +52/+57 |
| active_only | .25 | +3/+14, -26.9 | -8/-30 | +16/-29 | +12/-33 |
| x_ao_newlow_asklow300 | 1.0 | +150/+140, -9.6 | +77/+74, -17.3 | +88/+64 | +95/+54 |
Champion: better in both halves and both qc, fills ~flat, worst run cut ~70%. active_only: qc-dependent sign (do NOT apply). x_ao_newlow_asklow300: clearly worse (halves its P&L, worst run worse) - do NOT apply.
## Risks
Champion is a small, still net-losing arm at TEST (-9 vs -23): this trims a loss, it does not create alpha. Same 60 files for all variants. Only 3 k values.
## Expected effect / priority
Champion TEST +10..+15, worst run ~ -3 (qc 1 and .25). MEDIUM (cheap, one param, champion-only). Test as a champion child arm `x_champ_ipk1` (k=1); judge on files after run 59.
