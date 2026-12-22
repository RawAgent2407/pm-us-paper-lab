# 043 bid-depth (quote the BUY below the best bid)

Status: IMPLEMENTED (forward-test arm x_depth03 only; no promotion)
Author: analyst pass 43   Date: 2026-12-22 12:50 UTC   Touches: bot.py (params bid_depth, bid_depth_k, default 0), arms.json (+x_depth03)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
- Pooled P&L over 35 rec files (halting replay): base -251.4, no_live_active -23.4, x_crypto -14.4; only active_only +32.2, champion +85.6 and x_fav* are positive. Every mm arm that quotes top of book (bid+0.001) buys the level that sweeping/informed flow hits: base 6356 fills, fees dominate (researcher: fees 156 -> 9 at depth 0.02).
- Worst single run: base -30.5, active_only -19.4 (TEST). A loss-cutter for mm arms that is not a stop/filter is needed because 8 stop/filter specs (034-041) were all rejected.
- Source: research/20261222-quote-bid-depth.md (priority 1). Own replay below.

## 2. Change
- bid_depth (price units, 0=off) and bid_depth_k (fraction of spread, 0=off): bp = bid + 0.001 - bid_depth - bid_depth_k*(ask-bid); skip BUY if bp <= 0.01. SELL rule unchanged. Default off.
- Arm x_depth03 = {bid_depth: 0.03} on BASE params (same limits as base: order_usd 5, max_pos 10, exposure 25, daily loss 5).
- Existing arms identical: replay (35 files, halting 30s tick, original bot.py vs patched) per-arm pooled P&L, byte-identical output:
  active_only 32.1547, base -251.4317, champion 85.5846, no_live -96.1228, no_live_active -23.3576, x_crypto -14.3512, x_fav80 22.714, x_fav85 19.5197, x_fav90 11.1432, x_fav_dip 32.8514 (both runs).
- Scripts: changes/043-bid-depth.py (+043-output.txt), 043-robust.py (+043-robust-output.txt). `python3 -c 'import bot'` ok.

## 3. Evidence it helps
- 35 files, 50/50 by file time (first 17 TRAIN, last 18 TEST). Variants tried: 6 depth settings x 4 base arms x 4 fill models = 96 cells (multiple-testing: read only consistent patterns; d03 chosen as best TRAIN for base and nla, not tuned on TEST).
- Fill models: sim (current), thru (depth buys fill only when print/ask is strictly below our price; nearly identical to sim), thru_pen (thru + buy fill price +0.01 = 1 adverse tick). No queue credit exists in bot.py; queue position at depth is NOT modelled (main risk).
- base vs base_d03 (halting): TRAIN -81.4 -> +12.2 (paired d +93.6 [+45.7,+138.7]); TEST -170.0 -> +91.5 (d +261.5 [+141.1,+452.0]); worst run -30.5 -> -3.75; fills 6356 -> 1866.
- thru_pen (1 adverse tick, harsh): base_d03 TRAIN -14.8 (d +66.6 [+12.9,+115.9]), TEST +42.8 (d +212.8 [+110.9,+363.1]), worst -5.9. Positive diff in all three thirds (+70/+126/+83), ex-top-3 markets TRAIN +52, TEST +154 (units 665/804). Sign survives.
- Depth 0.02: same direction (base_d02 TEST +136, penalty +38). 0.005/0.01 weaker.
- REJECTED parts: champion (min_spread .02): TEST gets worse in all depth variants (+124 -> +40..+115; d03 diff -84 [-262,+79]); active_only: sim TEST +109 but middle third diff -46, penalty TRAIN -16 TEST +55, ex-top3 TEST -18.7 -> not robust, no ao arm. nla: tiny (fills 57-113).
- Honest limits: base is a loser arm so a better base is a low bar; absolute result with 1-tick penalty is TRAIN -14.8 / TEST +42.8 (pooled +28). Queue-less fills at 3c below bid are optimistic: forward test is the real validation.

## 4. Alternatives considered
- Do nothing: base stays -251 pooled (but base is not the champion, so no live harm; only value is a new forward arm).
- Depth on active_only/champion: rejected above (not robust / worse TEST).
- bid_depth_k (spread-relative): TRAIN ok but TEST on base +37..+53 under halting, lower than fixed depth; fixed depth simpler.

## 5. Risks and rollback
- Optimistic deep fills (no queue); few fills (~1.9k over 35 files); inventory at flatten is smaller. Detect: forward fills/P&L far below replay (replay expects roughly +2.6/file sim, +0.8 penalty). Revert: delete x_depth03 from arms.json (params default off).

## 6. Independent cross-check (SKEPTIC)
- NEEDED: base pooled -251 is real but base is not the champion; value is a forward arm only.
- ENHANCES: re-ran 043-bid-depth.py on origin/main bot.py (ec3b629), 35 files: reproduces exactly. simH base ctl TRAIN -81.41/TEST -170.02 -> d03 +12.15/+91.47 (d +93.6 [+45.7,+138.7], +261.5 [+141.1,+452.0]); thru_pen +1 tick: -14.81/+42.78 (d +66.6 [+12.9,+115.9], +212.8 [+110.9,+363.1]); worst run -30.5 -> -3.75. champion d03 TEST diff -84 (CI spans 0), ao d03 diff +17..+71 CI spans 0: both correctly excluded. 96 cells, d03 not TEST-picked. Caveat: no queue model and 5s fill delay not tested; 3c-deep buys fill only on prints through our price, which is the key optimism; thru_pen TRAIN still negative. Replay-vs-forward gap is already large for base (replay -251 vs forward -22 in one run), so forward fill count is the test.
- SAFE: all existing arms (9 non-depth) per-market pnl+fills byte-identical old vs new bot.py over 35 files (halting 30s tick). Change is default-off params; BUY only, sell/limits/accounting untouched; bp<=0.01 skipped; inventory checks use deeper bp (held*bp smaller than at top of book, so max_pos_usd check admits slightly more shares per $, but order_usd and max_exposure still cap). x_depth03 uses BASE limits; no risk-limit change. Hand P&L on 2 markets not redone this pass (engine untouched for existing paths).
- REGIME: 35 files, one ~4-week window, NFL/NBA-heavy; ex-top3 holds for base per author.
- Standing: forward-test only. Promotion needs >=100 forward x_depth03 fills with P&L>=0 at thru_pen cost.
VERDICT: CLEAR (forward-test arm only; objection to any promotion until forward evidence)

## 7. Decision (MANAGER)
- APPROVE forward test only (x_depth03, base limits, no risk-limit change). Needed: base pooled -251 (not the champion, so value is a new forward arm). Enhances: replay TEST d +212.8 CI [+110.9,+363.1] even with a 1-tick penalty, Skeptic reproduced, CLEAR. Weak: no queue model for 3c-deep fills, one window. NO promotion until >=100 forward fills with P&L >= 0. Manager 12:55 UTC Dec 22.

## 8. Post-deployment review
- (pending) judge after >=100 forward fills of x_depth03: expect positive fills vs sim; if P&L < 0 with fills near 3c depth, queue optimism confirmed -> revert.
