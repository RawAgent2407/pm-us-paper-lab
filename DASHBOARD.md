DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-20 03:50 UTC (09:20 IST Dec 20). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Newest run 24 (landed 00:38 UTC Dec 20): base -11.25 (209 fills, LOSS, HALTED) | no_live -2.26 (LOSS) | active_only +11.38 (373 fills, PROFIT on paper but HALTED, outlier-type) | no_live_active -0.57 (LOSS) | champion -0.13 (40 fills, LOSS ~flat) | x_crypto 0.00 (no trades) | x_fav80/85/90 +3.36/+2.50/+1.67 (4 fills each, INCONCLUSIVE). No arm has >=100 validated units.
Previous (run 23): base -7.72 LOSS, champion +7.56 (16 fills, INCONCLUSIVE).
Last big result: run 21 (landed 07:52 UTC Dec 19): base -35.10 (LOSS, HALTED) | active_only +36.04 (3-game outlier) | x_fav80/85/90 +6.03/+4.51/+2.87 (7 fills each, INCONCLUSIVE). Run 23 champion gain is 16 fills, not evidence (019: absolute edge ~+0.4/run).
Pooled: not recomputed since run 12 (every arm LOSS then). Runs 13-20 are mostly LOSS; positives are outlier-type.
Section 8 DECISION (champion min_spread 0.012, 48h mark passed): forward 8 runs, 210 fills, total +0.74 vs +25.4 predicted (val CI lower bound +2.7). It beats no_live (-24.4) only because skipping live games/futures helps; the min_spread piece did not deliver. REVERTED: champion now {skip_live: true} (main 3982560). Optimizer may re-propose; it needs its own gate.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 24 (job 50527281007) pushed 00:38 UTC Dec 20. Next job started ~00:38, expected to push ~06:15 UTC (11:45 IST); only a STOP file stops it.
Optimizer: 23:09 UTC KEEP (best variant max_bid 0.7: val +7.3 CI [+1.1,+14.7] over 61 units; needs 100 units, no promotion). Champion {skip_live, min_spread 0.02} PROVISIONAL, forward run 21 +0.34, 22 -0.00, 23 +7.56, 24 -0.13; section 8 due 05:24 UTC Dec 21.
main 5432ac5: imports OK, replay of run 24 OK (00:50 UTC). rec/ 5.1M, no pruning needed.
Claude agents (last push UTC): Analyst 03:22 (change 024 REJECTED) | Data engineer 12:56 (12h cadence, due ~00:56) | Explorer 00:41 | Skeptic 00:36 | Researcher 00:06 | Manager 00:55. No agent idled.
Problems needing you: NONE.

=== ARMS (same feed) ===
9 arms on main after this pass: base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_crypto, x_fav80/85/90 (owner-authored, hold-to-result).
RETIRED 12:55 UTC (rule: last 3 forward runs sum < -$3): x_no_sports -13.34 (runs 19-21: -6.08,-3.20,-4.05), x_band -7.11 (-1.90,-0.99,-4.22). x_crypto -2.98 (abstains, ~1 fill/run) kept, one more small loss retires it.
x_fav80/85/90 runs 21-23: x_fav80 +6.03/0/-0.91; ~18 cumulative fills, INCONCLUSIVE, settle proxy optimistic. x_crypto last 3 (0.00,-0.28,-2.23)=-2.51, kept (threshold -3; one more small loss retires it).
Retired earlier (2b47435): x_boring, x_fillcap, x_poscap, x_livefix, x_swing_mom, x_swing_fade.

=== CHANGES (details: changes/NNN-*.md) ===
id | what | needed? | enhances? | Skeptic | decision | forward result
001 | 4 research candidates | no (0 fills) | untestable | CLEAR | REJECT | n/a
002 | 4 new specs | not shown | untestable | CLEAR | REJECT | n/a
003 | nla vs champion | gain = 1 market | CI spans 0, 36 units | CLEAR | REJECT | n/a
004 | pooled nla vs champion | no new param | <100 units, sign unstable | CLEAR | REJECT | n/a
005 | category filters, fill cap, markouts, x_ arms | yes (sports ~85% of early loss) | unproven | CLEAR (forward only) | APPROVE forward test only | none yet (<100 units, all LOSS)
006 | livefix + swing arms | diagnostic | WORSE than champion | CLEAR | APPROVE then RETIRED | replay worse
007 | run 4 pooled recheck | no | no | CLEAR | REJECT | n/a
008 | run 7 pooled recheck + 4 specs | no | nla CI spans 0 | CLEAR | REJECT | n/a
009 | run 8 pooled recheck | no | nla CI spans 0 | CLEAR | REJECT | n/a
010 | run 9 pooled recheck + fee/gross split | no code | nla CI [-13.9,+26.5] spans 0; gross negative | CLEAR | REJECT | n/a
011 | run 10 pooled recheck | no | nla CI [-12.8,+26.8]; x_no_sports [-0.5,+8.0] | CLEAR | REJECT | n/a
012 | run 11 pooled recheck | no | nla +9.01 is one market; CI [-7.7,+46.4] | CLEAR | REJECT | n/a
013 | run 12 pooled recheck | no (gross negative) | nla CI [-10.6,+44.0], ex-top-3 -0.76; x_crypto abstention | CLEAR | REJECT | n/a
014 | run 13 pooled recheck | no (gross negative) | active_only +38.66 is one NBA game (ex-it -0.75); x_crypto abstention | OBJECTION (on unreviewed main commits: x_fav + min_spread), 014 itself sound | REJECT | n/a
015 | x_fav80/85/90 hold-to-result (owner commits, retro review) | yes (all MM arms gross-negative) | in-sample +17.98 on 20 games, 0 forward fills; settle proxy optimistic | CLEAR (forward test only) | APPROVE forward test only, no promotion | none yet (0 fills)
016 | long-dated taker carry (no code) | untestable (no outcomes) | NO: all 15 cells negative train+test | CLEAR | REJECT | n/a
017 | pregame favorite drift (no code) | unproven | NO: <=6 units/cell, sign flips | CLEAR | REJECT | n/a
018 | market loss stop for active_only | tail losses real | NO: TEST worse for k1.5/3/5 | CLEAR | REJECT | n/a
019 | champion min_spread 0.02 context (no code) | loss avoidance only | absolute ~0; train gain = 2 markets | CLEAR (descriptive) | KEEP provisional; 0.03 x_ arm not added | forward run 21 +0.34
020 | game_markets_only filter for active_only (no code shipped) | ~$1/run | NO: train -5.1, worst test run worse (-14.35 vs -8.88) | CLEAR | REJECT | n/a
021 | buy ladder (no code shipped) | no | NO: active_only train +33.6 -> test -58.6 (overfit), base ~0 | CLEAR | REJECT | n/a
022 | live-only price band on buys (no code shipped) | tail control | NO: active_only TEST +124 -> +25..+40, paired CI < 0 | pending | REJECT | n/a
023 | live elapsed-time buy window | tail control yes | NO (removes outlier gains) | CLEAR | REJECT | n/a
024 | extend extreme price band (no code shipped) | not shown | NO: TRAIN-best loses TEST (-46.8); TEST winners TRAIN-negative | pending | REJECT | n/a
Optimizer re-promoted min_spread 0.02 at 05:24 (provisional; 019 Skeptic CLEAR as descriptive: offline TEST gain vs skip_live +33.6 CI [21.2,45.8] is loss avoidance, absolute ~+0.4/run, not +25; forward clock starts 05:24; section 8 at 05:24 UTC Dec 21). Earlier: Manager REVERTED the optimizer's min_spread 0.012 (forward +0.74 vs +25.4 predicted, 210 fills). Champion is now equivalent to the no_live arm. Optimizer gate was 100 units, CI lower bound +2.7, after 4 earlier non-passing checks and 20 candidates (multiple-testing risk). Finding: champion's edge over base is skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), all UNVERIFIED web ideas. Newest pass 00:06: fav-mode specs (calibration, horizon, bid depth, event cap, group-sum).
Explore: min_spread pocket does NOT reproduce (robustness note); no forward test requested. Rejected: flow-follow, jump-reversion, selection, sibling arbitrage, sibling lead-lag, long-dated carry (cost-dominated, 00:40). ROTATION active x_fav80. Explorer 12:41: active_only winner drill-down (3 games), game_markets_only filter spec.

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker. ~63% of champion loss is the end-of-run taker flatten fee (hypothetical on open inventory).
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile; nla gains are outlier-driven.
- x_crypto's apparent gain is abstention, not skill.

=== WHEN TO CHECK ===
Next Manager pass ~06:50 UTC Dec 20 (12:20 IST); run 25 expected ~06:15 UTC (11:45 IST). Champion (min_spread 0.02) forward clock started 05:24 UTC Dec 19; 48h decision 05:24 UTC Dec 21 (10:54 IST).
Next optimizer run: ~4-5h cadence (last 19:52 UTC), expect ~00:30 UTC Dec 20.
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
