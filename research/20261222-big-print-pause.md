# big-print-pause: stop buying after a large print at/below our bid
Priority 1 (loss cut for the winner `champion`; unusual aggressive-sell size is the one feature not yet used). Status: UNTESTED by Analyst; Researcher prototype below is PRELIMINARY (34 files, 17/17 split, no CIs).
## Idea
A big sell-aggressor print through the best bid is what informed/forced flow looks like; our resting bid one tick inside is then the next to be hit, and the price keeps going. Pause BUYS in that market for T seconds. Differs from signed-flow-filter (needed side; rejected: no data) and trade-burst-cap (counts prints, not size): rec "t" rows have q (shares) and bid is known from the latest "b" row, so side = (price <= bid) and size are derivable.
## Sources (all unverified for Polymarket US; none gives a number)
- Adverse selection / toxic-flow pull logic on sports exchanges: https://sharpbetsclub.substack.com/p/market-microstructure-on-sports-exchanges (practitioner blog, unverified)
- Brown, Adverse Selection, Speed Bumps and Asset Market Quality (Betfair in-play, working paper): https://ueaeco.github.io/working-papers/papers/afe/UEA-AFE-070.pdf
## Spec (Analyst, default OFF)
- Params: `bigprint_q` (shares, 0 = off) in {100, 300}; `bigprint_pause_s` in {300, 900}.
- Rule: in Engine.trade(slug, price, qty, now): if bigprint_q>0 and qty >= bigprint_q and book bid known and price <= bid: block[slug] = now + pause_s. In allowed(): return False while now < block[slug] (existing allowed=False path = no buys, still tries to exit inventory). Applies per arm cfg (use the cfg of each arm; block dict per arm).
- Data: rec "t" rows (p, q) + latest "b" row. No new recording needed.
## Prototype (Researcher, scratch harness 20261222-scripts/big_print_pause.py: per-file Engine, tick() every 30 s so halts fire, first 17 files = TRAIN)
| arm | ctrl TRAIN/TEST (worst run) | q100/300s | q100/900s |
|---|---|---|---|
| champion | +16.5 / +16.6 (-10.1) | +35.1 / +19.2 (-2.9) | +30.9 / +15.3 (-2.9) |
| no_live_active | -12.9 / -7.1 (-10.0) | -11.5 / -6.7 (-7.4) | -12.1 / -10.2 (-7.4) |
| base | -81.4 / -147.9 | -103.8 / -144.5 | -105.2 / -142.5 |
| active_only | -5.9 / +51.5 (-19.4) | -53.0 / +28.4 | -41.2 / +28.1 (-9.4) |
| x_live_ms02 | -38.6 / +133.8 | -0.1 / +22.8 | +16.1 / +9.0 |
Reading: champion better in BOTH halves and worst run -10 -> -3 (champion only has 608 fills; 17 runs a half; noise is large). ao / x_live_ms02 / base-TRAIN lose most of their P&L because their fills are mostly in live markets where big sell prints through the bid are routine: for those arms the filter removes the edge (or exposes that the edge was picking up falling knives that happened to bounce). Fill count for champion rose (608 -> 712) which is odd and must be checked (halt timing).
## What Analyst should do
Run champion + no_live_active with q {100,300} x pause {300,900}, nohalt AND halting replay, 50/50 split, paired per-market diff CI. Accept for champion only if both halves >= ctrl and worst-run improves; do NOT apply to ao-type arms. Check why fills rose. Expected effect: champion worst-run loss -5..-7, P&L +0..+19 per 17 runs if real.
## Risks
n tiny; champion 3-4 halts total; sign on ao/live arms strongly negative, so this is a champion-only (non-live) filter; threshold q is in shares not USD (price-dependent).
