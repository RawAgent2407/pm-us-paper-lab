Researcher pass 28, 2026-12-24. PAPER ONLY. Own replay (42 rec files, halves by file, halting 30 s tick, NO CIs, crude queue haircut qc). Scripts: research/20261222-scripts/pass28_ao_tail.py (per-prefix table), pass28b_proto.py; outputs pass28_ao_tail_output.txt, pass28b_output.txt.

## Idea
active_only's whole edge sits in two market types and every other type loses. Gate BUYs by the slug's first token (market type): `aec-` single-game moneyline, `tsc-` totals, vs `asc-` spreads, `tec-` championship futures, `aimrc-` AI-company rankings, `aachc-`, `cpc-`... This is NOT the rejected category gate (skip_cats uses coarse sports/crypto/other; here aec, asc, tec are all "sports").

## Evidence (active_only, per-market P&L summed by prefix, TRAIN/TEST = file halves)
aec +52.2/-11.7 (37/24 units) | tsc +36.9/+11.2 (2/3 units!) | asc -10.7/-12.1 | tec -3.6/-14.7 | aimrc -12.3/-8.3 | aachc -2.4/-4.5 | all other prefixes ~0 or negative. Every losing prefix is negative in BOTH halves, so a TRAIN-only allowlist {aec,tsc} was available before TEST was seen (walk-forward valid for the prefix choice; the choice of 2 vs 4 prefixes and the grid is still tuned on these files).

## Spec
- New param `allow_prefix` (list, default [] = off). In strategy(): `if cfg['allow_prefix'] and s.slug.split('-')[0] not in cfg['allow_prefix']: no BUY` (sells of held inventory unchanged). Existing arms byte-identical at default. Also usable as `skip_prefix` (mirror).
- Try: {aec,tsc}, {aec}, skip {asc,tec,aimrc,aachc}. Forward arm: `x_ao_pfx` = active_only + allow_prefix [aec,tsc]; and the same on x_ao_sz2.
- Needs only slug in rec/ (have it).

## My numbers (TRAIN/TEST, worst run, fees)
| arm | qc | control | allow aec+tsc | allow aec | skip asc,tec,aimrc,aachc |
|---|---|---|---|---|---|
| active_only | 1 | +40.9/-48.2, -20.2, fees 28.9 | +62.3/+51.3, -15.6, fees 2.9 | +34.7/+58.9, -15.6 | +54.8/+34.8, -15.8 |
| active_only | .25 | +10.1/-57.9, -21.7 | +31.4/+31.2, -16.4 | +1.2/-2.8 | +22.7/+28.0 |
| x_ao_sz2 | 1 | +48.4/+118.7, -13.5, fees 9.5 | +43.7/+148.5, -6.7, fees 0.5 (thirds +20/+109/+63) | +35.4/+90.9, -7.6 | +46.9/+147.8, -6.7 |
x_ao_sz2 at qc .25: control +26.3/+77.1 -> allow aec+tsc +21.2/+123.7, worst -12.9 -> -6.6 (run was still finishing; later rows may be missing in the output file).
Fees collapse (29 -> 3) because tec/asc inventory was being flattened at taker fee. The loss of active_only's last third (-92 at qc1) disappears (-0.2).

## Risks
- tsc is 5 units total: the qc .25 gain for {aec,tsc} vs {aec} (+31 vs -3) rests on tsc. Prefer testing both; treat {aec} as the conservative arm.
- Prefix gate is arm-specific: champion (skip_live) has ZERO fills in aec/tsc (live games), so allow {aec,tsc} makes it inert. Do not apply to champion.
- 204 markets, 20+ prefixes, grid searched on the same files = selection risk; forward test needed. New prefixes (other sports/leagues) are excluded by an allowlist: also a coverage loss, state in the arm.
- Expected effect: active_only loses its non-aec loss tail (-48 TEST) and keeps its aec edge; worst run -20 -> -16. Rank: HIGH (cheapest, biggest, targets the winner's loss tail).
