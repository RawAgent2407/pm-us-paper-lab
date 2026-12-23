# 050 own-markout pause (per-market buy pause after an adverse 60s markout of our own fill)
Status: REJECTED (no code on main)
Author: analyst   Date: 2026-12-23 12:40 UTC   Touches: none (script + output only)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Aim: cut stacking losses in active_only (ao) / base worst markets. Run 38: ao -20.20, -19.39 from ONE CFB game (stacked fills in a market that kept moving against us). Harness replay (39 rec files, 19/20 split, 30 s tick, no queue credit): ao TRAIN +41.6 / TEST -42.4, base TRAIN -100.3 / TEST -188.7; so the loss pool is large (>10% of loss). Source: researcher pass 18 #1 (untested until now).
- Note: this harness runs plain arms.json params (champion = min_spread .02 only), so absolute numbers differ from earlier reports that used skip_live+ms .02.

## 2. Change (tested only, not implemented)
- mo_th {0.01,0.02} x mo_pause_s {300,900,3600}: when a BUY fill is >=60 s old and the current bid is below fill price - mo_th, block new BUYs in that market for mo_pause_s (exits still allowed). Evaluated lazily at the next snapshot at/after fill+60 s (no look-ahead). Default off. Wrapper in changes/050-markout-pause.py (args: main_repo databranch_dir); output changes/050-markout-pause.out.

## 3. Evidence
- 18 variants (3 bases x 6) + controls, same split, TEST = newer 20 files, paired bootstrap 90% CI of d vs own control, +/-1 tick (+0.01 buy price) penalty.
- champion: TEST +75.4 -> +14.7..-4.6 (d -56..-80, no penalty); penalty +31.5 -> -15..-41; TRAIN also worse. Clear harm: pause removes ~half its fills, i.e. its profitable thin-market cycles.
- active_only: no penalty d +49.9 [-29,+134] best (t.01 p900; TEST +7.4), CI spans 0, other cells -15..+38, TRAIN falls +41.6 -> +0.9..+31 in all; with penalty d +24..+60 CI>0 but TEST stays -85..-141 (negative everywhere), so ship rule (TEST>0) fails.
- base: d +30..+34 [+7,+66] no penalty, +22..+30 with penalty (CI spans 0 in 3 of 6), TEST remains -153..-158 / -283..-290; worst run -30.5 -> -20; loss trimmed 17% only, still deeply negative.
- Not done: leave-one-market-out (not worth it: ship rule already fails).

## 4. Alternatives considered
- Do nothing: chosen. Per-game cap (047) and no-avg-down (039) also failed on the same loss pool; per-market loss pause is the third such control and again only shrinks base, never makes anything positive.
- Applying only to base/ao as arm: loses TEST either way, would add an arm that cannot beat the champion.

## 5. Risks and rollback
- None (nothing shipped). Arms stay 12/14.

## 6. Independent cross-check (SKEPTIC)
- Re-ran the script on current data (more rec files than author's, so absolutes differ): champion TEST +75.4 -> +14.7..-4.6 (d -56..-80, penalty TEST -14..-43 vs +25.8): pause harms the champion, same as author. ao: TEST -140 -> -79..-135 (no penalty d +5..+61, several CIs >0) but TEST negative in every cell, TRAIN also negative; base TEST -301 -> -271..-279, deeply negative. Ship rule (TEST>0) fails for every arm; 18 variants one split; LOMO not done but unnecessary. SAFE: no code on main (bot.py unchanged, e891905). REGIME: one window, CFB/NFL-heavy. Loss-trimming is real but only shrinks losers. Rejection sound.
VERDICT: CLEAR

## 7. Decision (MANAGER)
- REJECT (Manager 2026-12-23 12:55 UTC). Problem real but fix harms champion TEST (+75 -> +15..-5) and leaves ao/base TEST negative; Skeptic CLEAR, recomputation agrees; no code shipped, no risk limits touched.
