DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-15 15:55 UTC (21:25 IST Dec 15). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Run 4 (job 49487527035, ID 1797319414, replay verified): base LOSS -4.35 | champion/no_live LOSS -0.94 | no_live_active LOSS -0.18 (1 fill) | active_only PROFIT +1.27 (343 fills, not halted). 5 runs pooled: base -22.34 LOSS, champion -8.39 LOSS, no_live_active +1.96 CI spans 0 INCONCLUSIVE, 192 units. Older lines below describe run 3 and 4-run pooled.
Run 3 (335 min, job 49441332244, ID 1797299290): base LOSS -$6.12 (459 fills) | no_live LOSS -$4.34 (39) | champion (skip_live) LOSS -$4.34 (39, identical to no_live)
active_only LOSS -$13.97 (1026 fills, HALTED) | no_live_active LOSS -$1.64 (35 fills, 12 markets). Run 2 had two PROFIT arms; run 3 has none.
Cumulative 4 runs / 1015 min (REPORT.md): base LOSS -17.99 (CI [-25.0,-11.0]) | no_live LOSS -7.45 (CI [-13.2,-2.0]) | active_only LOSS -22.02 (CI spans 0, 2 halted runs) | no_live_active +2.14 (CI [-5.3,+11.7] spans 0, INCONCLUSIVE as profit).
>=100 units: yes (164 run-market units, pooled). Champion is a LOSS in all 3 real runs and pooled (-7.45, CI < 0). no_live/no_live_active are BETTER than base (paired CI>0) = base is bad, not proof of profit.
Signs flip between runs (no_live_active -0.82, +4.60, -1.64): regime noise. No promotion without a change report + Skeptic CLEAR. Paper money only.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49487527035 finished OK 12:58 UTC; job 49545513072 started 12:58 UTC (18:28 IST), ends ~18:30 UTC (00:00 IST Dec 16).
Optimizer (GitHub, every 4h): last run 12:47 UTC Dec 15 = WAIT (then 4 recordings; 5 now, need 6); previous run 14:37 Dec 14, so the cron fires irregularly (22h gap).
main: imports OK, replay works on newest rec (reproduces run 3 for base/no_live/no_live_active/champion; active_only differs: replay +2.99 unhalted vs live -13.97 halted). rec/ 948K (5 files), no pruning needed.
Claude agents: Manager 3h (this pass 15:55 UTC) | Analyst last push 12:21 | Skeptic 12:35 | Researcher 12:06 | local user session pushed 005/006 at 18:37-18:41 IST | Explorer: no file (waiting for data) | Data engineer 00:55.
Problems needing you: NONE. (Watch: optimizer cron is irregular; recordings accumulate anyway.)

=== ARMS (same feed; max 8) ===
NOW 14 ARMS (over the 8 cap): 5 above + x_no_sports, x_boring, x_crypto, x_fillcap, x_poscap, x_band, x_livefix, x_swing_mom, x_swing_fade (added on main by a local session, forward test only; they start reporting with the next job). Prune at next pass.
base, no_live, active_only, no_live_active, champion(skip_live=true; never promoted). Runs 1 and 3: all arms LOSS. Run 2: active_only and no_live_active PROFIT, others LOSS.
Most loss comes from live-game markets (base vs no_live: -4.44 vs -0.85) and active_only trades heavily in few markets (23) and halted.
Champion = skip_live is the least-bad arm but still LOSS; it is not a profit claim.

=== CHANGES (each needs changes/NNN-*.md: needed? enhances? Skeptic CLEAR? Manager decision?) ===
id | what | needed? | enhances? | Skeptic | decision | forward
001 (changes/001-all-research-candidates-rejected.md) | 4 research candidates | no (0 fills at the time) | untestable | CLEAR | REJECT (wait for data) | n/a
002 (changes/002-new-research-specs-rejected.md) | 4 new specs (imbalance gate, exit decay, quote depth, fee-aware spread) | not shown (1 fill file; loss 222% one market) | untestable | CLEAR | REJECT (wait for >=6 recordings) | n/a
004 (changes/004-run3-pooled-no-live-active.md) | pooled no_live_active vs champion, 53 units | champion LOSS; no new param | +9.59 CI [+1.03,+19.36] but <100 units, 'avoid inactive markets', sign unstable | CLEAR | REJECT (keep forward test) | n/a
Re-review 001/002 once >=6 recordings (4 now; job 49487527035 will make 5, est. ~13 UTC). no_live_active is the one arm to watch (3 runs: -0.82, +4.60, -1.64); needs a change report + Skeptic.
003 (changes/003-no-live-active-vs-champion.md) | no_live_active vs champion (arm exists) | champion LOSS, gain is 1 market | CI [-0.12,+15.7] spans 0, 36 units | CLEAR | REJECT (keep forward test) | n/a
005 (changes/005-step1-filters-markouts-boring-arms.md) | category filters, fill cap, markouts, 6 x_ arms; skip_live bug found | yes (sports ~85% of loss) | unproven, in-sample only | pending | APPROVE forward test only | n/a
006 (changes/006-livefix-and-swing-arms.md) | x_livefix, swing arms | diagnostic | in-sample WORSE than champion | pending | APPROVE forward test only | n/a
Nothing promoted; champion unchanged. Finding (005/006): champion's edge over base comes from skipping long-dated futures, not live games.

=== RESEARCH (12 specs by the Researcher, all UNVERIFIED web ideas; Explorer: waiting for data) ===
Top priority: markout-diagnostic (measure post-fill markouts first), short-longshot, signed-flow-filter, category-filter (snooping risk).
Also: imbalance-gate (needs bid/ask sizes recorded in rec/ - data gap), exit-decay, quote-depth, fee-aware-spread, toxicity-cooldown, favourite-band, inventory-skew, lead-time-window.

=== HONEST CAVEATS FROM THE TEAM ===
- Recordings have no book depth (sizes), so exchange liquidity-reward programmes cannot be modelled yet.
- The Polymarket US fee schedule is unconfirmed; the bot assumes 0.0695*q*p*(1-p) taker, 0 maker (conservative).
- One run = one regime: tests need >=6 recordings for the optimizer and a held-out validate set.
- Skeptic: champion loss is 222% one market (joebur -1.89; other 11 markets +1.04); active_only does not replay exactly (live halted/304 fills vs replay 498 unhalted).
- 'fees' in analyst tables = flatten fee on open inventory (hypothetical), not realised fees.
- Loss attribution (live markets, halted active_only) is from one run only; not yet evidence for a change.

=== WHEN TO CHECK ===
Dec 15 ~18:35 UTC (00:05 IST Dec 16): job 49545513072 lands (first run with the x_ arms; 6 recordings). Next Manager pass ~18:55 UTC (00:25 IST).   Dec 15 ~19-20 UTC (00:30-01:30 IST Dec 16): 6 recordings, first optimizer/validate split possible.
In 4-7 days: is any champion CLEAR by the Skeptic and holding up on new data?   Stop all: add file STOP to the data branch.
