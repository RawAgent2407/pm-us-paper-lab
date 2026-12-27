# Ask-side fresh-low BUY skip (`asklow_win_s`): no BUY while the ASK is at its W-second low
Pass 42, 2026-12-27. Status: POSITIVE, best loss-cut found in several passes; still own replay, selection risk (6 variants x 3 arms x 2 qc on the same 56 files). Scripts: 20261222-scripts/pass42_proto.py, pass42_paired.py, outputs pass42_*.txt.
## Idea
changes/065 (newlow) blocks BUYs when the BID is at a W-s low. Same logic on the ASK side: an ask printing fresh lows means sellers are lowering offers (sell pressure / news), and our penny-improved bid then fills into a falling book. This is a different series from bid-lows: ask can fall while bid is flat (spread compressing from above), so it is not just newlow again. Mechanism = hypothesis (adverse selection, Bartlett & O'Hara Kalshi, https://conference.nber.org/conf_papers/f243677.pdf, snippet-level, not Polymarket US; Angelini et al. in-play mispricing after surprises, https://cris.unibo.it/retrieve/8c5e3d3d-d36f-4279-b566-da91767d1a5c/information_efficiency_angelini_de_angelis_singleton.pdf, exchange data, not PM). Web search this pass found NO direct evidence for or against fading drops; a June 2026 Polymarket paper (arXiv 2606.04217) says trade direction is positively autocorrelated, i.e. momentum, which supports not buying into drops.
## Spec (Analyst; ~4 lines next to the newlow block in Engine.snap)
- `asklow_win_s` default 0 (off); test 300 (900 is NOT consistent, see below). Keep per-market deque of (t, ask) like `s.bids` (1000 s).
- If `ok and asklow_win_s>0`: `lo = min(ask over last W s)`; if `sn.ask <= lo` then `ok=False` (BUY blocked, exits unchanged, identical to the newlow path).
- Arms: add `x_ao_newlow300_asklow300` = x_ao_newlow300 + asklow_win_s 300; also active_only and champion + asklow 300 as paired checks. Needs only `b` rows in rec/.
## Own result (halves by file, halting 30 s tick; qc = at-price print credit; paired = per-file diff vs same arm without the lever, 4000-resample bootstrap)
| arm | qc | paired total | 95% boot | files up/down | worst run |
|---|---|---|---|---|---|
| x_ao_newlow300 | 1.0 | +108 | [+24,+199] | 41/14 | -20.5 -> -9.6 |
| x_ao_newlow300 | .25 | +79 | [+21,+138] | 42/13 | -14.0 -> -10.3 |
| active_only | 1.0 | +165 | [+63,+275] | 38/17 | -20.8 -> -15.3 |
| active_only | .25 | +76 | [-10,+149] | 44/11 | -21.7 -> -19.1 |
| champion | 1.0 | +14 | [-9,+37] | 29/19 | -10.1 -> -7.6 |
| champion | .25 | +4 | [-11,+17] | 30/17 | -8.2 -> -7.6 |
x_ao_newlow300 qc1: TRAIN +105/TEST +94 -> +163/+144, thirds +54/-9/+154 -> +80/+52/+176 (all positive), fees 33.6 -> 23.1, fills flat (22221 -> 22183). qc .25: +68/+41 -> +103/+85, thirds all positive, fees -33%.
## Risks
- W900 is weaker (x_ao_newlow300 qc1 +58 CI [-12,+131], qc .25 worst -19.2): not monotone in W, so 300 may be a lucky cell. Top-3 files carry about 40-60% of the gain (top3 +63 of +108).
- 6 variants x 3 arms tested on the same files; Analyst should test on files recorded AFTER run 56 (forward arm) before believing the size. Champion effect is within noise; it is the tail (-10.1 -> -7.6) that is consistent.
- Overlap with newlow300 on the bid side: effect on top of an arm already carrying newlow is what is measured (x_ao_newlow300 row), so it is incremental.
## Priority: HIGH (cheap, tested incremental, cuts worst run on all 3 arms at both qc). Implement as forward arm first; this is the one aimed at cutting losses of the current winners.
