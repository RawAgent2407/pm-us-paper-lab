# live_size_mult: shrink BUY size once the game is live (active_only loss cut, no exit)
Researcher pass 25, 2026-12-23. PAPER ONLY. Own replay; no CIs.

## Idea
active_only's tail losses come from live games (run 38: -19.39 on one CFB game, 2 correlated legs). Analyst already rejected a live price BAND, an elapsed CUTOFF and a per-game $ CAP (non-monotonic). None tested a plain size multiplier after event start, which keeps the live-game flow (the source of active_only's +TRAIN) but cuts the dollars at risk per fill. Source for why live is toxic: Bartlett & O'Hara (NBER f243677) informed flow; Brown UEA Betfair in-play adverse selection (snippet). Unverified for Polymarket US.

## Spec
- New param `live_size_mult` (default 1.0 = off). In strategy(): if event start `ev` (rec meta) satisfies `ev <= now <= ev + 6h`, `qty = max(1, int(qty * live_size_mult))` for BUYs only. Try {0.5, 0.25}. Arm: `x_ao_live25` = active_only + 0.25.
- Needs meta start times (in rec 'meta' rows) and clock; no new data.
- Script: pass25_proto.py variant ('livesz', mult).

## My numbers (active_only, 38 files)
| qc | control TRAIN/TEST, worst | x0.5 | x0.25 |
|---|---|---|---|
| 1.0 | +41.6/-34.3, worst -20.2 | +7.9/-25.8, -21.7 | -13.6/+8.6, worst -10.9 (thirds -23/+20/-2) |
| 0.25 | +11.1/-42.5, worst -21.7 | -28.5/-31.2, -20.3 | -0.0/-31.5, worst -12.3 |
Reading: worst run is cut roughly in half at x0.25 under both qc, but TRAIN gain also vanishes at qc 1 (the +TRAIN of active_only lives in the live games) and TEST stays negative at qc .25. So this is a RISK cut, not alpha. Champion and base: champion inert (skip_live already blocks live); base improves TEST -172 -> -136 at x0.25 only.

## Risks
Trades away active_only's upside; would be an arm whose P&L is ~0 with smaller tail. Ship rule: keep only if worst run improves AND TEST sign >= control under +-1 tick penalty. Likely outcome: REJECT as alpha, accept as risk knob for the Manager.
