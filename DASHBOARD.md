DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-15 06:55 UTC (12:25 IST Dec 15). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
Run 2 (335 min, job 49381942796, ID 1797279170): base LOSS -$7.44 (117 fills) | no_live LOSS -$2.25 (45) | champion (skip_live) LOSS -$2.25 (45, identical to no_live)
active_only PROFIT +$1.65 (160 fills, not halted) | no_live_active PROFIT +$4.60 (41 fills, 10 markets). Run 1 was LOSS on all arms (champion -$0.85).
Cumulative 3 runs / 680 min (REPORT.md): base LOSS -11.88 | no_live LOSS -3.10 | active_only LOSS -8.06 (CI spans 0) | no_live_active +3.78 (CI [-2.44,+13.20] spans 0, INCONCLUSIVE as profit).
>=100 units: yes (106 run-market units, pooled). Champion is a LOSS in both real runs. Paired vs base: no_live and no_live_active BETTER than base (CI>0) = base is bad, not proof of profit.
Signs flip between runs (active_only -9.7 then +1.7): regime noise. No promotion without a change report + Skeptic CLEAR. Paper money only.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49381942796 finished OK 01:47 UTC; job 49441332244 started 01:47 UTC (07:17 IST), ends ~07:20 UTC (12:50 IST).
Optimizer (GitHub, every 4h): last result 14:37 UTC Dec 14 = WAIT (1 rec); its only run was a manual dispatch, the schedule has NOT fired in 16h (GitHub cron delay or disabled). Now 3 recordings, still <6.
main: imports OK, replay works on newest rec (reproduces run 2 numbers). rec/ 388K, no pruning needed.
Claude agents: Manager 3h (this pass 06:55 UTC) | Analyst last push 06:20 | Skeptic 06:36 | Researcher 00:06 | Explorer: no file (waiting) | Data engineer 00:55.
Problems needing you: NONE. (Watch: optimizer schedule not firing 16h; recordings accumulate anyway.)

=== ARMS (same feed; max 8) ===
base, no_live, active_only, no_live_active, champion(skip_live=true; never promoted). Run 1: all LOSS. Run 2: active_only and no_live_active PROFIT, others LOSS.
Most loss comes from live-game markets (base vs no_live: -4.44 vs -0.85) and active_only trades heavily in few markets (23) and halted.
Champion = skip_live is the least-bad arm but still LOSS; it is not a profit claim.

=== CHANGES (each needs changes/NNN-*.md: needed? enhances? Skeptic CLEAR? Manager decision?) ===
id | what | needed? | enhances? | Skeptic | decision | forward
001 (changes/001-all-research-candidates-rejected.md) | 4 research candidates | no (0 fills at the time) | untestable | CLEAR | REJECT (wait for data) | n/a
002 (changes/002-new-research-specs-rejected.md) | 4 new specs (imbalance gate, exit decay, quote depth, fee-aware spread) | not shown (1 fill file; loss 222% one market) | untestable | CLEAR | REJECT (wait for >=6 recordings) | n/a
Re-review 001/002 once >=6 recordings (est. Dec 16 ~06 UTC). no_live_active is the one arm to watch (2 runs: -0.82, +4.60); needs a change report + Skeptic.
003 (changes/003-no-live-active-vs-champion.md) | no_live_active vs champion (arm exists) | champion LOSS, gain is 1 market | CI [-0.12,+15.7] spans 0, 36 units | CLEAR | REJECT (keep forward test) | n/a
Nothing promoted; champion unchanged.

=== RESEARCH (8 specs by the Researcher, all UNVERIFIED web ideas; Explorer: waiting for data) ===
Newest: imbalance-gate (needs bid/ask sizes recorded in rec/ - data gap), exit-decay, quote-depth, fee-aware-spread.
Older: toxicity-cooldown, favourite-band, inventory-skew (likely inert at $10 max pos), lead-time-window.

=== HONEST CAVEATS FROM THE TEAM ===
- Recordings have no book depth (sizes), so exchange liquidity-reward programmes cannot be modelled yet.
- The Polymarket US fee schedule is unconfirmed; the bot assumes 0.0695*q*p*(1-p) taker, 0 maker (conservative).
- One run = one regime: tests need >=6 recordings for the optimizer and a held-out validate set.
- Skeptic: champion loss is 222% one market (joebur -1.89; other 11 markets +1.04); active_only does not replay exactly (live halted/304 fills vs replay 498 unhalted).
- 'fees' in analyst tables = flatten fee on open inventory (hypothetical), not realised fees.
- Loss attribution (live markets, halted active_only) is from one run only; not yet evidence for a change.

=== WHEN TO CHECK ===
Dec 15 ~07:30 UTC (13:00 IST): job 49441332244 results land (4 recordings); next Manager pass ~09:55 UTC (15:25 IST); check optimizer ran.   In ~2 days: 3+ recordings, first paired CIs.
In 4-7 days: is any champion CLEAR by the Skeptic and holding up on new data?   Stop all: add file STOP to the data branch.
