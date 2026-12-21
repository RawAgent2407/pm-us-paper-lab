DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-21 12:55 UTC (18:25 IST). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Newest run 31 (pushed 10:11 UTC Dec 21, 335 min, 7527 trades, no halts): base -8.90 (400 fills, LOSS) | no_live -3.97 (LOSS) | active_only +0.63 (691 fills, PROFIT, tiny) | no_live_active -3.03 (LOSS) | champion +0.10 (12 fills, flat) | x_crypto -0.05 | x_fav80/85/90/dip +1.07/+0.80/+0.49/+0.86 (1 fill each, INCONCLUSIVE). No arm has >=100 validated units.
Champion forward runs 21-31 = +13.55 (outlier runs 23/25/29 carry it). x_live_ms02 and x_fav_dip forward clocks: x_live_ms02 starts run 32 (it was added after run 31 started), x_fav_dip 1 fill so far.
(older results follow)
Run 30 (pushed 04:36 UTC Dec 21): base -6.96 (LOSS) | no_live -15.26 (LOSS) | active_only -19.48 (LOSS) | no_live_active +0.77 (PROFIT, small) | champion -6.73 (LOSS) | x_crypto -0.03 | x_fav80 +0.59 / x_fav85 -0.98 / x_fav90 +3.32 (few fills, INCONCLUSIVE). No arm has >=100 validated units.
Champion forward runs 21-30 = +13.45 (3 outlier runs carry it; others net negative). Section 8 (min_spread 0.02 piece, 48h passed): vs no_live over the same 8 runs (12-19 07:52 on) champion +13.1 vs no_live -29.8, consistent with the offline +33.6 loss-avoidance prediction but outlier-driven: KEEP, not proven.
MANAGER ACTION 06:55 UTC: optimizer promote at 05:50 (fa86444) dropped skip_live from champion (val +99 CI [18,184], 165 units, replay only). REVERTED (main 0599882): champion = {skip_live, min_spread 0.02}. Reason: re-enables live games where every forward arm without skip_live loses (base -52 over 8 runs), no forward data, gain looks like live-game outliers, no Skeptic review. Its claim is now forward-tested as arm x_live_ms02.
(older results follow)
Newest run 29 (landed 23:00 UTC Dec 20, 335 min, 53607 trades): base -7.43 (193 fills, LOSS, HALTED) | no_live -8.27 (LOSS, HALTED) | active_only -13.09 (129 fills, LOSS, HALTED) | no_live_active +1.46 (PROFIT, 84 fills, HALTED) | champion +8.92 (75 fills, PROFIT, INCONCLUSIVE) | x_fav80 -5.67 / x_fav85 -7.02 / x_fav90 -2.53 (6 fills each, LOSS: same single reversal) | x_crypto NO TRADES. No arm has >=100 validated units.
Previous: run 28 (17:25 UTC) base -8.67 LOSS, champion -0.84, active_only -2.11; run 27 base -3.96 LOSS; run 26 champion +4.33, x_fav85 +3.86.
Last big result: run 21 (landed 07:52 UTC Dec 19): base -35.10 (LOSS, HALTED) | active_only +36.04 (3-game outlier) | x_fav80/85/90 +6.03/+4.51/+2.87 (7 fills each, INCONCLUSIVE). Run 23 champion gain is 16 fills, not evidence (019: absolute edge ~+0.4/run).
Pooled: not recomputed since run 12 (every arm LOSS then). Runs 13-20 are mostly LOSS; positives are outlier-type.
Section 8 DECISION (champion min_spread 0.012, 48h mark passed): forward 8 runs, 210 fills, total +0.74 vs +25.4 predicted (val CI lower bound +2.7). It beats no_live (-24.4) only because skipping live games/futures helps; the min_spread piece did not deliver. REVERTED: champion now {skip_live: true} (main 3982560). Optimizer may re-propose; it needs its own gate.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): run 31 (job 50729269020) pushed 10:11 UTC Dec 21, stop=time, no halts; run 32 expected ~15:45 UTC (21:15 IST); only a STOP file stops it (absent).
Optimizer: 05:50 UTC PROMOTE of a skip_live-less champion, reverted by Manager (see bottom line); before that 23:39 UTC KEEP (best variant max_bid 0.7: val +0.76 CI [-3.6,+5.0] over 70 units; fails gate). Champion {skip_live, min_spread 0.02} PROVISIONAL, forward runs 21-29: +0.34,-0.00,+7.56,-0.13,+4.33,+0.00,+0.00,-0.84,+8.92 = +20.18 (runs 23/25/29 carry it; 75 fills in run 29); section 8 due 05:24 UTC Dec 21.
main 0599882: imports OK (12:55 UTC); STOP file absent. rec/ 7.5M (29 files), no pruning needed.
Claude agents (last push UTC): Skeptic 12:35 (034, 035 CLEAR) | Analyst 12:22 (035 rejected) | Researcher 12:06 (pass 18) | Explorer 12:40 | Data engineer 00:56 (12h cadence, next ~12:56) | Manager 12:55. No agent idled.
Problems needing you: NONE.

=== ARMS (same feed) ===
11 arms on main (cap 14): base, no_live, active_only, no_live_active, champion (skip_live + min_spread 0.02, provisional) + x_crypto, x_fav80/85/90 (owner-authored, hold-to-result) + x_live_ms02 (new 06:55: {min_spread 0.02} without skip_live, forward test of the optimizer claim) + x_fav_dip (new, Analyst 031, forward-test only, runs from run 30).
RETIRED 12:55 UTC (rule: last 3 forward runs sum < -$3): x_no_sports -13.34 (runs 19-21: -6.08,-3.20,-4.05), x_band -7.11 (-1.90,-0.99,-4.22). x_crypto -2.98 (abstains, ~1 fill/run) kept, one more small loss retires it.
ROTATION active now champion (switched from x_fav85 after its -7.02 in run 29). x_fav80 last 3 (run 27 0, 28 0, 29 -5.67) = -5.67 (below -3 but protected: keep-list; x_fav arms are owner-authored; run 30 +0.59, run 31 +1.07 since, last 3 = -4.0, keep-list). x_crypto last 3 ~ -0.1. Earlier x_fav80 runs 21-23: +6.03/0/-0.91; ~18 cumulative fills, INCONCLUSIVE, settle proxy optimistic. x_crypto last 3 (0.00,-0.28,-2.23)=-2.51, kept (threshold -3; one more small loss retires it).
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
022 | live-only price band on buys (no code shipped) | tail control | NO: active_only TEST +124 -> +25..+40, paired CI < 0 | CLEAR | REJECT | n/a
023 | live elapsed-time buy window | tail control yes | NO (removes outlier gains) | CLEAR | REJECT | n/a
024 | extend extreme price band (no code shipped) | not shown | NO: TRAIN-best loses TEST (-46.8); TEST winners TRAIN-negative | CLEAR | REJECT | n/a
025 | x_fav maker (passive) entry, harness only | taker cost ~10% of upside | NO: maker fills 8 vs 21 TRAIN (adverse selection), TEST edge = one run | CLEAR | REJECT | n/a
026 | max_spread cap on buys (harness only, nothing shipped) | no (cap moves base TRAIN <=+-4) | NO: no variant beats control on TEST | CLEAR | REJECT | n/a
027 | fav take-profit exit (harness only, nothing shipped) | no (tail not shown, ~6 fills/run) | NO: TEST diff vs hold -5.8..-10.3, CI<0; TRAIN also negative | CLEAR | REJECT | n/a
028 | realized round-trip loss lock (harness only) | no (next cycle after loss +0.06 vs +0.07 after win) | NO: all 18 variants lower TRAIN+TEST, active_only TEST diff CI<0 | CLEAR | REJECT | n/a
029 | x_fav pregame floor + max_open (harness only) | weak (<100 units) | NO: every floor lowers TRAIN and TEST, worst run not improved | CLEAR | REJECT | n/a
030 | activity gate sweep (min_recent_trades x window) for active_only (harness only) | no (no leak shown) | NO: TRAIN-best ao_3_10 +7.7 on 19 variants, worst TEST run worse (-9.2 vs -8.9); other winners tuned on TEST | CLEAR | REJECT | n/a
031 | x_fav_dip: buy favourite after a scare (peak>=0.85, price 0.70-0.85), default-off params + forward arm | yes (x_fav85 worst run -7.02 from one reversal) | UNPROVEN: TEST +8.36 CI [+0.9,+18.3] but TRAIN diff CI [-3.0,+1.7], 25 games, 14 variants | CLEAR (forward only; standing objection to promotion) | APPROVE forward test only; promote needs >=60 fresh games | 0 forward games
032 | last-trade recency gate for active_only/base (harness only) | loss-cutting yes | NO: champion/x_fav85 worse, ao TRAIN-best worst run -40.65 vs -28.48, fills 3-4x inflation unexplained | CLEAR (rejection) | REJECT | n/a
033 | realized-vol gate (harness only) | tail control | NO: no variant helps champion/base/active_only | CLEAR (rejection) | REJECT | n/a
034 | fav_max_elapsed_h: skip late fav entries (harness only) | weak (Explorer n12 only) | NO: all H<=2 lower TRAIN (CI<0) and TEST, worst run not improved | CLEAR (rejection) | REJECT | n/a
035 | fav slip breakeven + entry-liquidity gate (harness only) | realism check yes | NO: nothing beats control; x_fav85 TEST +7.3 -> +0.5 at 2c slip, x_fav90 -1.7 at k=1 spread | CLEAR (rejection) | REJECT; fav promotion blocked until >=60 fresh games | n/a
OPT-0550 | optimizer: drop skip_live from champion | no (live arms lose forward) | replay only, no forward | none | REVERTED by Manager | x_live_ms02 forward arm
Optimizer re-promoted min_spread 0.02 at 05:24 (provisional; 019 Skeptic CLEAR as descriptive: offline TEST gain vs skip_live +33.6 CI [21.2,45.8] is loss avoidance, absolute ~+0.4/run, not +25; forward clock starts 05:24; section 8 at 05:24 UTC Dec 21). Earlier: Manager REVERTED the optimizer's min_spread 0.012 (forward +0.74 vs +25.4 predicted, 210 fills). Champion is now equivalent to the no_live arm. Optimizer gate was 100 units, CI lower bound +2.7, after 4 earlier non-passing checks and 20 candidates (multiple-testing risk). Finding: champion's edge over base is skipping long-dated futures, not live games.

=== RESEARCH / EXPLORE ===
Research: specs in research/ (INDEX.md), all UNVERIFIED web ideas. Newest pass 16 (00:06 Dec 21): bid-uptrend gate, extreme size tilt, open-market breadth cap (loss-tail/size ideas; none tested yet). Pass 15 top: fill-queue-credit validity gate.
Explore: 00:40 Dec 21 independent check: Analyst's fav_dip is NOT an independent edge (non-dip 0.70-0.85 favourites earn the same, +0.125 vs dip +0.107), so 031 stays forward-test only at best. Favourite edge shrinks on newest games (0.7-0.9: older +0.18, newer +0.10); gate 60 games not met. Rejected: flow-follow, jump-reversion, sibling arbitrage, long-dated carry, late carry 0.95-0.99, momentum filter.

=== HONEST CAVEATS FROM THE TEAM ===
- rec/ lacks trade side and book sizes: adverse-tick, delay and leave-one-market-out tests are impossible; liquidity rewards cannot be modelled.
- Polymarket US fee schedule unconfirmed; bot assumes 0.0695*q*p*(1-p) taker, 0 maker. ~63% of champion loss is the end-of-run taker flatten fee (hypothetical on open inventory).
- One weekend / one regime; units are not independent (same markets recur); 'CI excludes 0' claims are fragile; nla gains are outlier-driven.
- x_crypto's apparent gain is abstention, not skill.

=== WHEN TO CHECK ===
Next Manager pass ~15:55 UTC Dec 21 (21:25 IST); run 32 expected ~15:45 UTC; next optimizer ~16:00 UTC (if it drops skip_live again I revert unless x_live_ms02 forward data supports it).
Next optimizer run: ~4-5h cadence (last 23:39 UTC), expect ~04:30 UTC Dec 21.
In 4-7 days: does any arm hold up on new data with Skeptic CLEAR? Stop all: add file STOP to the data branch.
