# Tighter per-market position cap (`max_pos_usd`, `order_usd`) on the winners (no code)
Pass 30, 2026-12-24. Status: SMALL POSITIVE as a LOSS CUT (worst run), not alpha. Own replay, 44 rec files, halting 30 s tick, halves by file, NO CIs, 8 variants on the same files = selection risk. Scripts: 20261222-scripts/pass30_proto.py, outputs pass30_*.txt, pass30q25_*.txt (x_ao_sz2 qc .25 rows incomplete).
## Idea
Existing params, zero new code. The worst single run on every winner comes from stacking inventory in one market (BASE max_pos_usd 10 = 2 clips of order_usd 5). Cap held notional per market at 5 (or 7.5) and optionally halve the clip. Difference to the rejected inv_taper (052): a hard cap, not a soft size taper; it is already an arms.json override, so the Analyst only needs a forward arm.
## Sources
None new; classic inventory-risk limit (Avellaneda-Stoikov style; Dalen arXiv 2510.15205 cited in earlier passes). Unverified for Polymarket US sports.
## Spec (arms.json overrides, nothing in bot.py)
- `max_pos_usd` in {5.0, 7.5} (default 10.0); and `order_usd` 2.5 with `max_pos_usd` 5.0.
- Apply to: champion, x_champ_notec, x_ao_sz2, x_ao_pfx. Data needed: rec/ only.
## Result (qc 1.0 / qc 0.25), TRAIN/TEST, worst run, fills
| arm | variant | qc1 TRAIN/TEST | worst | qc.25 TRAIN/TEST | worst |
|---|---|---|---|---|---|
| champion | base | +17.9/+7.0 | -10.1 | +11.8/-3.0 | -8.2 |
| champion | pos 5 | +18.1/+10.9 | -6.3 | +10.3/+1.5 | -7.5 |
| champion | pos 7.5 | +17.8/+12.5 | -6.3 | +10.8/-3.2 | -8.2 |
| champion | ord 2.5, pos 5 | +21.2/+7.6 | -2.3 | +10.6/-0.9 | -4.5 |
| x_champ_notec | base | +21.9/+11.8 | -10.1 | +11.3/+2.0 | -8.2 |
| x_champ_notec | pos 5 | +20.7/+11.5 | -6.3 | +9.7/+4.0 | -7.5 |
| x_champ_notec | ord 2.5, pos 5 | +21.4/+6.6 | -2.0 | +11.5/+1.9 | -2.1 |
| x_ao_sz2 | base | +65.5/+103.4 | -13.5 | +39.5/+64.2 | -12.9 |
| x_ao_sz2 | pos 5 | +55.1/+126.7 | -11.1 | n/a | |
| x_ao_sz2 | ord 2.5, pos 5 | +60.6/+85.2 | -5.3 (thirds +19.9/+109.5/+16.5) | n/a | |
| x_ao_pfx | base | +73.1/+8.8 | -15.6 | | |
| x_ao_pfx | ord 2.5, pos 5 | +53.9/+17.9 | -14.4 | | |
## Risks
Worst-run improvement is real in the replay but small for pos 5 on champion (-10.1 -> -6.3, ~one market); the clip-2.5 arm costs P&L on TEST (x_ao_sz2 -18) and adds fills (fees come down though). Cap changes the sim's fill count only slightly, so queue-credit artefacts are not the driver. Selection risk: variants picked after seeing the same 44 files. Not significant without CIs.
## Expected effect
Champion/x_champ_notec worst run -10 -> -6 at flat P&L (+-3); x_ao_sz2 worst -13.5 -> -11 (pos 5) or -5 (clip 2.5, costs about 18 P&L). Rank: MEDIUM-LOW on EV, HIGH on ease. Reject if CI of d(TEST) is below 0 and worst run does not improve at +-1 tick.
