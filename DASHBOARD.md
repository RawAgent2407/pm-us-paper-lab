DASHBOARD - Polymarket US paper lab (PAPER ONLY, no real money, no live-trading code)
Updated: 2026-12-15 00:55 UTC (06:25 IST Dec 15). The Manager agent rewrites this every ~3h; check the date above.

=== BOTTOM LINE ===
LOSS on every arm in the first real run (335 min, 6377 book updates, 3828 trades, ID 1797259046).
base LOSS -$4.44 (166 fills)  |  active_only LOSS -$9.71 (304 fills, HALTED by loss limit)  |  no_live LOSS -$0.85 (48 fills)
no_live_active LOSS -$0.82 (43 fills)  |  champion (skip_live) LOSS -$0.85 (48 fills, identical to no_live).
>=100 units: only base and active_only; one 5.5h run is a single regime, so this is not a verdict on the idea.
Offline replay by Manager reproduces the numbers (active_only -9.54 after halt handling). Paper money only.

=== IS IT RUNNING? ===
Paper chain (GitHub Actions): YES. Job 49311095554 finished OK 20:12 UTC (success); job 49381942796 started 20:12 UTC (01:42 IST), still in progress at 00:55 UTC, ends ~01:45 UTC (07:15 IST).
Optimizer (GitHub, every 4h): last run 14:37 UTC = WAIT (1 recording, needs 6). No newer run seen by 00:55 UTC (schedule lag); will re-check.
main: imports OK, replay works on newest rec file. rec/ 124K (no pruning needed).
Claude agents: Manager 3h (this pass 00:55 UTC) | Analyst last push 00:20 | Skeptic 00:35 | Researcher 00:06 | Explorer 16:40 (waiting for data) | Data engineer: no push yet.
Problems needing you: NONE.

=== ARMS (same feed; max 8) ===
base, no_live, active_only, no_live_active, champion(skip_live=true; never promoted). All 5 are LOSS in run 1.
Most loss comes from live-game markets (base vs no_live: -4.44 vs -0.85) and active_only trades heavily in few markets (23) and halted.
Champion = skip_live is the least-bad arm but still LOSS; it is not a profit claim.

=== CHANGES (each needs changes/NNN-*.md: needed? enhances? Skeptic CLEAR? Manager decision?) ===
id | what | needed? | enhances? | Skeptic | decision | forward
001 (changes/001-all-research-candidates-rejected.md) | 4 research candidates | no (0 fills at the time) | untestable | CLEAR | REJECT (wait for data) | n/a
002 (changes/002-new-research-specs-rejected.md) | 4 new specs (imbalance gate, exit decay, quote depth, fee-aware spread) | not shown (1 fill file; loss 222% one market) | untestable | CLEAR | REJECT (wait for >=6 recordings) | n/a
Re-review 001/002 once >=6 recordings.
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
Dec 15 ~02:00 UTC (07:30 IST): job 49381942796 results should land; check optimizer ran.   In ~2 days: 3+ recordings, first paired CIs.
In 4-7 days: is any champion CLEAR by the Skeptic and holding up on new data?   Stop all: add file STOP to the data branch.
