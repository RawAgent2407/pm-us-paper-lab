# spread_size_s0: scale BUY size by quoted spread (fee-aware size, not a filter)
Researcher pass 25, 2026-12-23. PAPER ONLY. Own replay; no CIs; grid of 2 values searched on the same 38 files (selection risk small but real).

## Idea
Edge per fill ~ half-spread minus fee p(1-p)*0.0695 minus adverse selection. Narrow-spread quotes carry little edge but the same $5 size and the same fee. Instead of a hard min_spread (band-min-spread, REJECTED by Analyst 046 as worse on worst run), shrink the clip smoothly when the spread is narrow. Because the cap is max_pos_usd, smaller clips just mean more small fills at the wide-spread moments.
Sources (snippets/secondary, unverified for Polymarket US): fee-aware quoting and size-vs-spread logic in Avellaneda-Stoikov style models, e.g. Feil & Nendel arXiv 2607.17991; Bartlett & O'Hara (NBER f243677) adverse selection. The result below is NOT from those papers; it is my replay.

## Spec
- New param `spread_size_s0` (default 0 = off). Rule in strategy() after building the BUY: `m = min(1.0, (s.ask - s.bid) / spread_size_s0); qty = max(1, int(qty * m))`. Sells unchanged. Try s0 in {0.03, 0.05, 0.08}. Arms: champion, base, active_only (add as `x_sprsz05` = champion + 0.05 for forward test).
- Needs only 'b' rows already in rec/.
- Script: research/20261222-scripts/pass25_proto.py (variant ('spreadsz', s0)); output pass25_output.txt.

## My numbers (halting 30 s tick, halves by file, qc = queue haircut on prints at our price)
| arm | qc | control TRAIN/TEST | s0=0.03 | s0=0.05 |
|---|---|---|---|---|
| champion | 1.0 | +15.3/+16.4 (thirds +14.4/+10.9/+6.5) | +17.4/+22.6 | +20.0/+23.7 (thirds +17.9/+13.9/+12.0) |
| champion | 0.25 | +8.3/+4.4 | +8.9/+6.7 | +11.7/+8.5 (thirds +9.1/+7.0/+4.1) |
| base | 1.0 | -100/-172 | -19/-82 | +4/-38 |
| active_only | 1.0 | +41.6/-34.3 | +26/+3.6 | +2/+17 (erratic) |
| active_only | 0.25 | +11/-42.5 | -15/-13 | -19/-2.5 |
Champion: all thirds improve at both qc, fees fall 25% (16.3 -> 12.3), worst run unchanged (-10.1). Fills rise (678 -> 756). Base/ao: loss shrinks a lot but never turns reliably positive; do not promote those.

## Risks
- More, smaller fills: check the sim does not over-credit tiny clips (print at our bid with qc). min qty 1 floor means at 1-2 share clips for high prices; check `max(1,...)`.
- Interacts with champion min_spread 0.02: only spreads in [0.02, s0) are scaled, so the effect is modest at s0=0.03 and the main driver at 0.05.
- Gain on champion is ~+4..+8 over 38 files = tiny in dollars; need paired CI and +-1 tick penalty (as Analyst 046/047) before believing.

## Expected effect
Champion +3..+8 per 38 files, fees -20%, worst run unchanged. Rank #1 by ease (6 lines) and breadth (works on base too). Reject if paired TEST d CI spans 0 under the +-1 tick penalty AND a third turns negative.
