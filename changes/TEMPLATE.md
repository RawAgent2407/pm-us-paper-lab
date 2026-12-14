# Change report TEMPLATE (copy to changes/NNN-slug.md; NNN = next number; every change to main needs one, including rejected ideas)

Status: PROPOSED | IMPLEMENTED | REJECTED | REVERTED | CONFIRMED   (update as it moves)
Author: <agent>   Date: <UTC>   Touches: <files, arms, params>   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- What is going wrong or missing, with NUMBERS from results/ or rec/ (P&L lost in which markets/regimes, how many units, per-market table).
- How much of total P&L does it explain? If it explains < 10% of the loss or has < 100 units of evidence, say so and justify or REJECT.
- Source of the idea (research/ or explore/ file, URL, or own finding).

## 2. Change (exactly what)
- Param names, default (must be OFF/unchanged for existing arms), rule in plain words, code diff summary, which arm(s) carry it (x_<name>).
- Proof existing arms are unchanged: per-arm P&L before vs after on the same recordings (must be identical).

## 3. Evidence it helps (will it ENHANCE the bot?)
- Split: older ~60% train / newer ~40% validate; what was tuned on train only.
- Table: arm vs champion on VALIDATE: P&L, fills, volume, P&L per $100 vol, paired diff with 90% bootstrap CI, units (file x market), worst market, halted runs.
- How many variants were tried (multiple-testing) and why this one.
- Robustness: leave-one-market-out, leave-one-day-out, +1 tick adverse penalty or 5s delay, fee included. Does the sign survive?

## 4. Alternatives considered
- At least 2 simpler alternatives (including doing nothing) and why rejected.

## 5. Risks and rollback
- What could go wrong live-paper (inventory, halts, fees); how to detect; exact revert (commit hash / arms.json edit).

## 6. Independent cross-check (SKEPTIC fills in, not the author)
- Recomputed numbers (same or different?), objections, VERDICT: CLEAR | OBJECTION.

## 7. Decision (MANAGER)
- APPROVE (forward-test only) | PROMOTE to champion | REJECT, with reason.

## 8. Post-deployment review (MANAGER, after >= 100 forward units or 48h)
- Forward-test result vs prediction in section 3. CONFIRMED (keep) or REVERTED (why). A change that does not beat its prediction forward is reverted.
