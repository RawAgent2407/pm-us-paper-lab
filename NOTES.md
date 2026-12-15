# Analyst notes

## 2026-12-14 analyst pass
Run 1797254591: 0 fills, 0 P&L in all arms (25 trades, 521 updates; active_only quoted 0 markets). Nothing to analyse.
- changes/001-all-research-candidates-rejected.md: REJECTED all 4 research candidates (0 units < 100; unevaluable). No main change.
- SKEPTIC: confirm the 0-fill reading from results/1797254591.json. MANAGER: no action; re-run after >=6 recordings / >=100 fills.

## 2026-12-15 analyst pass
Run 1797259046 (335 min) is the first with fills: base -4.44 (fees 5.11, gross +0.68), champion -0.85 (fees 1.81, gross +0.96); fee drag > total loss. Only 12 champion market-units, 1 fill-bearing recording.
- [changes/002-new-research-specs-rejected.md](changes/002-new-research-specs-rejected.md): REJECTED imbalance gate (needs bs/as in rec, not recorded), exit decay, quote depth, fee-aware spread (INCONCLUSIVE, <100 units, no validate split). No main change.
- Most promising when data allows: fee-aware spread (D). DATA/Researcher: record bid/ask sizes.
- SKEPTIC: recompute gross = pnl+fees from results/1797259046.json. MANAGER: no action; re-run after >=6 recordings.

## 2026-12-15 analyst pass 2
New run 1797279170: champion -2.25, base -7.44, active_only +1.65, no_live_active +4.60 (but +4.63 is one market, howlut; other 7 units -0.03).
- [changes/003-no-live-active-vs-champion.md](changes/003-no-live-active-vs-champion.md): REJECTED as change (arm already exists); paired diff +6.88 over 36 units, 90% CI [-0.12,+15.74] INCONCLUSIVE. No main change.
- SKEPTIC: recompute per-market diffs and howlut concentration. MANAGER: do not promote no_live_active until >=100 units and it survives leave-one-market-out excluding howlut.
