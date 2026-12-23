# spread_size_pow + spread_size_drop: quadratic spread-scaled BUY size, drop dust clips
Researcher pass 26, 2026-12-23. PAPER ONLY. Own replay, NO CIs, 39 rec files, halves by file, halting 30 s tick. Extends the Analyst's x_sprsz05 (048). Scripts: research/20261222-scripts/pass26c_proto.py, pass26d_proto.py (outputs pass26c_output.txt, pass26d_output.txt).

## Idea
x_sprsz05 scales the clip by min(1, spread/s0) with a 1-share floor. Narrow spreads (1c) still get a 1-share clip, and those dust fills are where the base/active_only losses and fees come from (fees 177 on base). Make the ramp convex and let the clip go to ZERO instead of the 1-share floor: qty = int(qty * min(1, spread/s0)**pow); if qty < 1 skip the BUY. With s0=0.05, pow=2, a 1c spread gets 0.04x (dropped), 2c 0.16x, 3c 0.36x, >=5c full. This is a soft min_spread that keeps the wide-spread fills at full size and the middle ones small.
Sources: the logic is Avellaneda-Stoikov style "size/spread must cover adverse selection" (handbook arXiv 2510.15205; Bartlett & O'Hara NBER f243677; maker-spread paper arXiv 2610.21510, search snippets only). None gives numbers for Polymarket US; the result below is my replay, unverified out of sample.

## Spec
- New params `spread_size_pow` (default 1 = current behaviour) and `spread_size_drop` (default 0 = keep max(1, ...) floor). Rule in strategy() after the BUY qty is built: `m = min(1.0, (s.ask - s.bid) / spread_size_s0) ** spread_size_pow; q = int(q * m); if q < 1: (drop ? skip the BUY : q = 1)`. Needs spread_size_s0 > 0. Sells unchanged. All defaults off, existing arms byte-identical.
- Try (s0, pow) in {(0.05, 2), (0.08, 2), (0.05, 3)} with drop=1. Forward arms: `x_ao_sz2` = active_only + the rule (s0 0.05, pow 2, drop 1); optionally `x_base_sz2` on base.
- Data: only 'b' rows in rec/ (already there).

## My numbers (s0=0.05; qc = queue haircut on prints at our price)
| arm | variant | qc | TRAIN/TEST | thirds | worst run | fees |
|---|---|---|---|---|---|---|
| active_only | control | 1 | +41.6/-42.4 | -15/+102/-88 | -20.2 | 26.6 |
| active_only | pow2, floor 1 (dust kept) | 1 | +34.2/+39.3 | -10/+86/-2 | -11.7 | 11.0 |
| active_only | pow2, DROP | 1 | +44.0/+124.5 | -3/+169/+3 | -13.5 | 9.1 |
| active_only | pow2, DROP | .25 | +23.8/+80.1 | -13/+129/-12 | -12.9 | 7.7 |
| active_only | pow2, floor 3 | 1 / .25 | +12/+28 / -10/-19 | | -20 | 15 |
| active_only | pow1 (linear), DROP | 1 / .25 | +2/+9 / -19/-13 | | -18 | 15 |
| base | control | 1 | -100/-189 | -71/-101/-117 | -30.5 | 178 |
| base | pow2, DROP | 1 / .25 | +42/+100 / +19/+76 | +0/+161/-19 | -13.1 | 16 |
| champion (skip_live+ms .02) | control | 1 | +15.3/+13.7 | +15.5/+14.1/-0.6 | -10.1 | 16.8 |
| champion | pow2, DROP | 1 / .25 | +21.0/+18.5 / n.a. | +19.8/+17.3/+2.3 | -10.1 | 9.7 |
Hard min_spread controls (no sizing): active_only ms 0.03 +12/+5, ms 0.05 +4/+87 (worst -22); base ms 0.05 +7/+141 (worst -22). So the soft rule beats a hard floor on TRAIN and worst run (-13 vs -22) at similar TEST; part of the gain IS "stop quoting 1c spreads".

## Risks (be sceptical)
- ~6 variants tried on the same 39 files, DROP is the best of them = selection risk. Middle third carries most of the TEST (+169 of +125 on active_only); thirds 1 and 3 are only ~0, i.e. the real claim is "losses vanish", not "alpha appears".
- Sim has no real queue; wide-spread (>=3c) fills are credited at the bid with qc only. Check with queue_credit 0.25/0 and the +-1 tick penalty from Analyst 046/048 before believing +125.
- Fills ~13k on active_only / base: judge per $100 volume and ex-top-3 markets; check top-3 concentration.
- Floor 3 shares and linear scaling both LOSE, so the dust-drop is what matters; fragile to the int() rounding at the 1-share boundary (try s0 0.04/0.06 as a robustness check, not a tuning grid).

## Expected effect
active_only/base: worst run -20..-30 -> about -13, fees -60..-90%, TEST from clearly negative to positive in my replay. Champion: +5 TRAIN/+5 TEST on top of x_sprsz05-like gains. Rank #1 (6-line change, it targets the active_only loss tail). REJECT if paired TEST d CI spans 0 under the +-1 tick penalty or if active_only TEST is still negative at qc 0.25.
