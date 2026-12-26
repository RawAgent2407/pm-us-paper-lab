# Round-number bid skip (champion only; weak, mixed)
Pass 37, 2026-12-26. Priority: LOW-MEDIUM (cheap, one param, but only champion benefits).
## Idea
Resting bids sitting exactly on a multiple of 5c (0.xx0 / 0.xx5) are in the deepest queue and fill mostly when a print goes THROUGH the cluster (informed/sweeping flow). Skip BUYs priced on those ticks.
## Sources
Round-number liquidity/clustering: [arXiv 2610.34787](https://arxiv.org/pdf/2610.34787) (2026 preprint, not peer-review checked, equities LOB), [Bloomfield/Chin/Craig 2025](https://cri.georgetown.edu/wp-content/uploads/2025/05/Bloomfield-Chin-Craig-2025-Georgetown-CRI-WP-revised-April-2025.pdf), [FX clustering arXiv 1307.5440](https://arxiv.org/pdf/1307.5440). Search snippets only; nothing for Polymarket US. Mechanism is a hypothesis.
## Spec
- Param `skip_round_c`: default 0 (off). If >0 and round(price*100) % skip_round_c == 0, drop the BUY_LONG order for that snapshot (sells untouched). Try 5 (primary), 10, 25.
- Data: only prices already in rec/.
## Own replay (51 rec files, halves by file, halting 30 s tick, NO CIs; scripts research/20261222-scripts/pass37*_proto.py + outputs)
- champion qc1: base TRAIN +25.3 / TEST -9.7, thirds +16.5/+16.6/-17.6, worst -10.1, fills 829, fees 21.4 -> skip5 +38.4 / -3.4, thirds +27.8/+18.0/-10.8, worst -7.3, fills 687, fees 18.3. skip10 +19.5/-5.0; qc .25: base +12.6/-8.4 -> skip5 +20.2/-5.6 (skip10 +7.9/-5.5, skip25 +17.2/-5.9).
- active_only qc1: skip5 +84.4/+64.6 -> +85.2/+93.3, worst -20.2 -> -23.3 (worse). no_live_active: small + TEST, worst -10 -> -7.5, still negative overall.
- x_ao_sz2 qc1: HURT (+103.5/+207.8 -> +82.4/+159.5; skip10 +77.5/+172.6). Do NOT apply to x_ao_sz2.
## Risks
Champion is still negative on TEST in every variant (-3 to -6); this trims the loss, not alpha. 3 grid values on same files; thirds improve but fewer fills (-17%) is partly the effect. Replay queue model cannot see queue depth, so the mechanism is untested.
## Expected effect
Champion: +5..+13 P&L per half, worst run -10 -> -7, fees -15%. Test as a champion-only arm (`skip_round_c` 5); reject if x_ao_sz2 family is the only thing the Manager cares about.
