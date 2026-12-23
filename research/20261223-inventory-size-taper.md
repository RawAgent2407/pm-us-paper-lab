# inv_taper: shrink the BUY clip as held inventory in that market grows
Researcher pass 27, 2026-12-23. PAPER ONLY. Own replay (39 rec files, halves by file, halting 30 s tick, NO CIs, crude queue haircut qc). Script: research/20261222-scripts/pass27_proto.py, output pass27_output.txt. 6 variants on the same files = selection risk.

## Idea
Today every BUY is a full order_usd clip until held*bid >= max_pos_usd, so the last clip into a market is as large as the first, and that is where a one-way move hurts. Taper it softly: qty *= max(0, 1 - inv_taper*held_usd/max_pos_usd), skip the BUY if int(qty) < 1. This is not no-avg-down (039, hard block, rejected) and not dd_taper (daily-loss based). Sources: the generic Avellaneda-Stoikov / inventory-bounded sizing logic (Optimal Market Making in Prediction Markets https://arxiv.org/pdf/2607.17991 ; Optimal Size in MM under Hawkes https://arxiv.org/pdf/2610.31903 ; Kalshi adverse selection https://law.stanford.edu/2026/04/21/adverse-selection-in-prediction-markets-evidence-from-kalshi/ ). Search snippets only, nothing verified for Polymarket US.

## Spec
- New param `inv_taper` (default 0.0 = off). In strategy(), after the BUY qty is built: `if inv_taper and held > 0: q = int(q * max(0.0, 1 - inv_taper * held * bp / max_pos_usd)); if q < 1: skip BUY`. Sells unchanged. Existing arms byte-identical at default.
- Try inv_taper in {0.5, 0.8, 1.0}. Forward arm: `x_taper` = champion + inv_taper 0.8. Data: only 'b' rows in rec/.
- Expected effect: champion worst run -10 -> -6..-7, P&L neutral to slightly up. Not an alpha lever.

## My numbers (TRAIN/TEST, worst run, fees)
| arm | qc | control | taper .5 | .8 | 1.0 |
|---|---|---|---|---|---|
| champion | 1 | +17.7/+11.4, -10.1 | +15.8/+13.1, -8.2 | +17.8/+12.6, -7.0 | +18.6/+14.2, -6.3 |
| champion | .25 | +11.8/-0.6, -8.2 | +11.4/-0.2, -7.0 | +11.7/+2.3, -6.3 | +10.4/+4.7, -7.1 |
| x_ao_sz2 | 1 | +44/+124, -13.5 | +47/+102, -11.1 | +42/+103, -10.0 | +46/+104, -10.4 |
| x_ao_sz2 | .25 | +24/+80, -12.9 | +34/+101, -13.1 | +28/+99, -13.4 | +29/+100, -13.7 |
| active_only (no size rule) | 1 | +41/-43, -20.2 | +47/-53 | +26/-45 | +31/-56 (worse) |

## Verdict
Champion: consistent small gain in worst run at both qc, thirds all >= control-ish (qc1 last third -0.6 -> +1.6..+3.3). Dollars are tiny (a few $ over 39 files), so it is a risk trim. x_ao_sz2: qc-dependent sign, TEST drops 20% at qc 1, no robust gain. active_only: do NOT apply. Rank: low-medium, champion only.
