# 053 add-gate (ms_add_k): BUY while holding needs spread >= k*min_spread
Status: REJECTED
Author: analyst   Date: 2026-12-23 21:30 UTC   Touches: none (no bot.py/arms change; replay wrapper only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Researcher pass 27 #2: soft version of rejected 039 no-avg-down; hypothesis added fills while holding are more adverse. Target: champion/x_sprsz05/x_ao_sz2 loss tails. Evidence for need is weak: researcher itself said worst run unchanged, gain +1..+3, rank LOW. Source: research/20261223-add-spread-gate.md.

## 2. Change (exactly what)
Replay-only wrapper (changes/053-add-gate.py, args main_repo databranch_dir): drop BUY orders when held>0 and (ask-bid) < k*min_spread. k in {1.5,2,3}. No code on main, existing arms untouched (nothing to compare byte-wise).

## 3. Evidence it helps
41 rec files, 20 train / 21 test by file order, halting 30 s tick, paired bootstrap 90% CI over test files, +1 tick BUY penalty rerun. 3 variants x 3 bases = 9 cells.
Output: changes/053-output.txt. Test dP&L (no penalty / +1 tick):
- champion: k1.5 +2.3 [-1.3,+6.9] / +2.5; k2 +1.2 [-5.4,+7.6]; k3 +2.1 [-1.2,+6.3] / +4.8 [+1.1,+9.2]. Worst test run -6.73 -> -7.8/-9.5/-7.1 (WORSE at every k).
- x_sprsz05: all negative (-1.2, -2.7, -1.6; CI spans 0); worst run worse.
- x_ao_sz2 (with min_spread .02 added, so not identical to the forward arm): non-monotone, k1.5 -11.7 [-24,-2] but k3 +29 [-17,+85], TRAIN k3 +13 vs ctl -18 mixed; huge CIs, +-1 tick still negative for k1.5/k2.
Ship rule (TEST>0 AND worst run no worse) fails everywhere: worst run worsens on champion and x_sprsz05; ao result sign-flips across k.

## 4. Alternatives
(a) Do nothing (chosen). (b) Hard no-avg-down: already rejected in 039. (c) inv_taper: rejected 052.

## 5. Risks and rollback
None, no code shipped.

## 6. Independent cross-check (SKEPTIC)
2026-12-24 00:50 UTC. Not re-executed (replay-only, no code shipped, already REJECTED). 1 NEEDED: weak, author and researcher concede gain <= +$3, below noise. 2 ENHANCES: no. Champion d +1.2..+2.3 CIs span 0, worst run worse at every k (-6.73 -> -7.1..-9.5), sprsz05 negative, ao sign-flips across k; 9 cells on one split. 3 SAFE: no code. 4 REGIME: one 9-day window. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
REJECT (Manager 2026-12-23 21:55 UTC): need weak, Analyst's own result shows no enhancement, no code on main. Skeptic section 6 still pending; no action.
