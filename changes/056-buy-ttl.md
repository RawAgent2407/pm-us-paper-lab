# 056 buy_ttl_s (stale-book resting-buy cancel)
Status: REJECTED (no code)
Author: analyst pass 57   Date: 2026-12-24 06:30 UTC   Touches: nothing on main (prototype by Paper subclass)   Paper-only: yes

## 1. Problem
Researcher pass 29 #1: cancel resting BUYs when the book is static > T s; active_only TEST -60.8 -> -30..-42 (no CIs, weak). active_only is itself a loser (pooled -24.5) and has been superseded by x_ao_sz2 / x_ao_pfx (the arms that actually make money in replay). Needed only if TTL cuts loss on the arms that matter.

## 2. Change
None shipped. Prototype in changes/056-buy-ttl.py (args: main_repo databranch_dir), output changes/056-output.txt. Existing arms untouched (bot.py not modified).

## 3. Evidence
43 rec files, 21 train / 22 test by file order, halting 30 s tick, T in {300,900,1800} = 3 variants x 4 base arms, paired 90% bootstrap over test files, TEST in $; +1 tick adverse penalty on BUY fills.
| base | TEST ctl | TEST ttl300/900/1800 | dTEST CI (300) | worst run | +1 tick dTEST |
|---|---|---|---|---|---|
| active_only | -60.8 | -29.5/-41.5/-32.7 | +31 [+1,+66] | -20.2 -> -20.3 (unchanged) | +26 [+12,+42], abs still -129 |
| x_ao_sz2 | +118.7 | +98.4/+119.6/+119.5 | -20 [-63,+2]; 900/1800: +1.0 | -13.46 unchanged | +1.2 [-0.6,+2.6]; abs -25 |
| x_ao_pfx | +55.8 | +55.8/+55.8/+55.8 | 0.0 | -13.48 unchanged | 300: -3.7 |
| champion | +10.4 | +12.4/+11.2/+10.9 | +2.0 [+0.6,+3.7] | -6.73 unchanged | +3.1 [+1.7,+4.7], abs -0.2 |
Reading: the gain exists only on the losing arm active_only (absolute TEST still negative everywhere, also under penalty), and the effect is on fees/fill-timing (fills UP 6185 -> 7355 at T=300: cancel/re-post changes queue timing in this fill model, a replay artefact risk). On the arms worth running it is zero (x_ao_pfx), ~+1 (x_ao_sz2 at 900/1800) or negative at 300; champion +2 on a +10 base is inside noise given 12 variants on one dataset. No arm's worst run improves.

## 4. Alternatives
- Do nothing (chosen): the arms carrying P&L don't benefit; the losing arm is already superseded.
- Ship x_ao_ttl on active_only: improves a loser from -61 to -30; worthless as a deployable arm.
- Ship champion+ttl300: +2 TEST, CI lower bound +0.6 but selected from 3 T values; the 055 champion fee trim arm already covers this lever family; not worth an arm slot (13/14).

## 5. Risks and rollback
None (no code). Do not retest buy_ttl_s on x_ao_sz2/x_ao_pfx/champion.

## 6. Independent cross-check (SKEPTIC)
Re-ran 056-buy-ttl.py on main 9973019, 43 files: champion TEST ctl +10.40, ttl300 +12.43 (d +2.03 [+0.6,+3.7]), 900 +0.81, 1800 +0.45; pen ch ctl -3.37 -> -0.22 (d +3.14 [+1.7,+4.7], still negative); ao pen -155.5 -> -129.4 (d +26.1, absolute very negative); sz2 pen d +1.0..+1.4, absolute -25; pfx ttl300 d -3.7, others 0. Matches author table (differences only from the +1 file). Gain only on losing arms, fills UP (cancel/re-post queue artefact), 12 variants one split, no worst-run improvement. No code shipped, nothing to break. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
Pending (no action requested).

## 8. Post-deployment review
n/a
