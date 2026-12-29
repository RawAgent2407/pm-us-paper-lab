# active_only small-clip arm (arms.json only): order_usd 1.5   [pass 50, TESTED, qc-dependent]
Idea: if a phantom-fill (queue credit) effect inflates active_only, smaller clips should lose less per phantom fill. Pure params, no code. Source of the question: own control run for 20261229-activity-scaled-size.md; no external source.
## Spec
arms.json: `x_ao_clip15` = {"min_recent_trades":3, "order_usd":1.5}; optional `x_ao_clip15p5` = same + "max_pos_usd":5. Default-off = existing active_only (order_usd 5, max_pos 10).
## Result (65 rec files, fresh Engine per file, paired bootstrap over files; qc = fraction of print qty credited to our order)
- qc 1: x_ao_clip15 -6 vs active_only (CI [-173,+141]); +max_pos 5: -46 [-238,+131]; order_usd 3: -60 [-182,+63]. No gain.
- qc .25: clip15 +175 [+43,+298] (total -141.7 -> +33.8, TR +14/TE +19); clip15+pos5 +164 [+38,+280] (worst run -24.1 -> -17.0); order_usd 3: +50 [-24,+122].
- Reading: the gain exists only if queue credit is low, i.e. it prices the phantom-fill optimism of active_only. It cannot be a profit source; it says active_only at full clip is NOT robust to qc .25 (total -141.7) while the act_n0 arm and small clip are. Use as validity control next to x_ao_act60.
## Priority: LOW-MEDIUM (cheapest possible; forward arm only if Manager wants a small-risk active_only; worst run unchanged at qc1 -21.4).
