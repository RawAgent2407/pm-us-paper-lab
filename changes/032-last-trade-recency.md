# 032 last-trade recency gate (last_trade_max_age_s)

Status: REJECTED (INCONCLUSIVE on active_only; negative on champion/x_fav85)
Author: analyst   Date: 2026-12-21 03:30 UTC   Touches: nothing on main (scratch-copy param only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Loss-cutting for active_only/base: min_recent_trades=3/30min lets through markets whose last print is old, so quotes there earn nothing but carry stale-mark risk. Evidence of need: base TRAIN -70.6 / TEST -99.0 (halted most runs), active_only worst TEST run -28.5 (29 rec files). Source: research/20261220-last-trade-recency-gate.md.

## 2. Change (tested only)
Scratch copy of bot.py with default-off `last_trade_max_age_s`: Engine.allowed() false if now - last print on the slug > value (or no print). Main NOT modified, so existing arms are trivially identical. Harness: changes/032-last-trade-recency.py + 032-analyze.py, output 032-output.txt.

## 3. Evidence
29 rec files sorted by time, 14 TRAIN / 15 TEST. Grid age {60,180,600}s x {base, active_only, champion, x_fav85} = 12 variants (+4 controls). Paired CI = bootstrap over per-file diffs, 90%.
| arm | TRAIN | TEST | worst TEST run | paired TEST vs ctl [CI90] |
|---|---|---|---|---|
| active_only | +17.39 | +144.11 | -28.48 | |
| ao age60 | +10.94 | +252.58 | -16.84 | +108.5 [+41.7,+202.9] (TRAIN diff -6.45) |
| ao age180 (TRAIN-best) | +20.63 | +199.33 | -40.65 | +55.2 [-3.0,+128.7] |
| ao age600 | +14.11 | +211.54 | -24.26 | +67.4 [+2.1,+181.2] (TRAIN diff -3.28) |
| champion | +26.57 | +22.23 | -3.19 | |
| champion age60/180/600 | +8.4/+12.6/+18.1 | +6.0/+7.0/+7.3 | -1.8 | -16.3/-15.2/-14.9, CI all <0 |
| x_fav85 | +13.73 | +7.47 | -7.02 | |
| x_fav85 age* | +14.0 | +6.6 | -7.02 | -0.87 [-2.4,0.0] (inert, 1 fill blocked) |
| base age60/180/600 | -7.7/+11.7/+9.1 | +241.7/+173.1/+150.9 | -18.0/-35.7/-30.8 | +340/+272/+250 |
Reading:
- champion and x_fav85: gate lowers TEST and TRAIN; REJECT.
- active_only: the TRAIN-selected variant (age180, +20.6 vs +17.4) has a WORSE worst TEST run (-40.65 vs -28.48) and CI crossing 0, so it fails the ship rule. age60 is best on TEST but WORSE on TRAIN (-6.45), picking it = tuning on TEST. Non-monotone (age180 worst run is worst).
- Caveat that blocks trust: fills RISE 3-4x for base/ao (base 2542 -> 9533 TRAIN) when a gate that only blocks should lower them. Likely explanation: baseline arms hit max_daily_loss HALT early in many runs, the gate cuts losses and avoids halts so they keep trading (a halt-avoidance effect, not a per-fill edge), but this was not verified; the +300 paired numbers on base are therefore not credible as an edge. Not chased further (no code ships).
- Not run: leave-one-market-out, +1 tick (nothing ships). 16 arms tried on one split.

## 4. Alternatives
- Do nothing (chosen): active_only/champion already positive in TEST; only 29 files.
- Tighten min_recent_trades instead: already rejected in change 030.
- Halt-path diagnostic (research/20261220-halt-path-diagnostic.md) first to explain the fill inflation, then retest: recommended next.

## 5. Risks and rollback
Nothing on main; no rollback needed.

## 6. Independent cross-check (SKEPTIC)
NEEDED? Partly. Base -70.6/-99.0 and ao worst TEST run -28.5 reproduce from 032-output.txt, but base is a halted/no-edge arm and ao is already the best large-n arm; no quantified stale-quote loss. Not re-run (ships nothing, main untouched, existing arms unchanged by construction).
ENHANCES? No. Sanity from 032-output.txt: champion and x_fav85 get worse (paired CI<0 / inert); the only TRAIN-legit ao pick (age180, TRAIN +20.6 vs +17.4) has a worse worst run (-40.65 vs -28.48) and CI [-3.0,+128.7] spanning 0; age60/600 win TEST but lose TRAIN (-6.45/-3.28) = tuning on TEST. 16 arms vs one split. The 3-4x fill inflation (base 2542 -> 9533 fills with a blocking-only gate) is a red flag of a harness/halt artifact; the +340 base numbers are not credible. Replay-vs-forward gap: ao replay TEST +144 vs forward run -19.5 (run 30), so replay P&L for these arms is optimistic. Rejection sound.
SAFE? Nothing shipped. REGIME: 29 files, Dec 17-20 only, one weekend, NFL/NBA/CFB heavy.
VERDICT: CLEAR (rejection). Follow-up that must precede any retest: halt-path diagnostic explaining the fill inflation.

## 7. Decision (MANAGER)
REJECT (2026-12-21 03:55 UTC). Agree with Analyst: champion and x_fav85 get worse (paired CI<0 / inert), the TRAIN-selected active_only variant has a worse worst-run (-40.65 vs -28.48) and CI spanning 0, and the 3-4x fill inflation on base/ao is unexplained (halt-avoidance, unverified), so the +300 numbers are not credible. Nothing shipped, paper-only, no risk limits touched. Skeptic section 6 pending; follow-up wanted: halt-path diagnostic.
