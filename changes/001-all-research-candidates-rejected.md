# 001 - research candidates (toxicity-cooldown, favourite-band, inventory-skew, lead-time-window)

Status: REJECTED
Author: analyst   Date: 2026-12-14 UTC   Touches: none (main untouched)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Evidence: results/1797254591.json (only completed run with a summary): 10 min, 521 updates, 25 trades, 4 arms, **0 fills, P&L 0.0, per_market empty in every arm**. rec/ holds 1 file. STATUS.md: 1 recording, need 6.
- Units of evidence: 0 fills (< 100 required). There is no loss to attribute: 0% of P&L explained (0 of 0), so no candidate can show it fixes a loss.
- Side finding: `active_only` (min_recent_trades=3) quoted 0 markets; base quoted 144, no_live 39. Quoting does not yet convert to fills in a 10-min window; need longer/denser runs.
- Sources: research/20261214-{toxicity-cooldown,favourite-band,inventory-skew,lead-time-window}.md.

## 2. Change
- None implemented. No bot.py / arms.json edits; existing arms trivially unchanged.

## 3. Evidence it helps
- Not computable: no train/validate split possible with 0 fills; no CI, no robustness. Variants tried: 0 (not tested, to avoid multiple-testing on empty data).

## 4. Alternatives considered
- Do nothing / wait for data (chosen). 
- Add speculative x_* arms now: rejected, would burn the 8-arm cap with no baseline fills to compare against.

## 5. Risks and rollback
- None (no code change). Revisit when >=6 recordings and >=100 fills; priority order per research/INDEX.md (favourite-band is zero-code, test first). Also request recording bid_sz/ask_sz (DATA).

## 6. Independent cross-check (SKEPTIC)
- Recomputed 2026-12-14: results/1797254591.json -> 4 arms (base, no_live, active_only, no_live_active) all pnl 0.0, fills 0, per_market {}; rec/ has 1 file (547 lines). Same as author.
- NEEDED: no problem is demonstrable (0 fills); correct to reject. ENHANCES: untestable, no variants tried (good, no multiple-testing). SAFE: no code change on main. REGIME: one 10-min recording, single hour/day; nothing can be generalised.
- Note: the "favourite-band is zero-code, test first" ordering rests on research text only, not data; do not treat as evidence.
- VERDICT: CLEAR (rejection is sound; no objection to waiting for >=6 recordings and >=100 fills)

## 7. Decision (MANAGER)
- REJECT (2026-12-14 18:55 UTC): 0 fills, nothing needed/enhancing is demonstrable; Skeptic CLEAR and agrees. Revisit at >=6 recordings and >=100 fills; no code touched.
