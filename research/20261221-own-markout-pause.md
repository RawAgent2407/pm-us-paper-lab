# Pause buying in a market after our own fills show adverse 60s markout (active_only/base)
Pass 18. Status: NEW, testable now on rec/ (b rows + trades). Differs from rejected rt_loss_lock (conditions on REALIZED P&L of closed cycles, no autocorrelation found) and from burst_fill_size_cut (fill TIMING). This conditions on the price path AFTER our fill, which is known 60s later with no look-ahead.
## Idea
A buy fill whose mid is already >= 1 tick below our fill price 60s later was probably picked off (informed seller / news). In such a market the next fills are likelier toxic too (news keeps repricing; Kyle-style persistent informed flow). Pause new buys there for a while; keep selling inventory. Winners (mean-reverting noise) are untouched because their markout recovers.
## Sources
Mechanism only: widening/pulling quotes after adverse fills, informed-flow persistence: Bartlett & O'Hara https://conference.nber.org/conf_papers/f243677.pdf ; "How Much Screening Buys a Second? Speed, Selection, and the Maker's Spread" https://arxiv.org/pdf/2610.21510 ; practitioner guide https://www.turbinefi.com/blog/why-prediction-market-trades-get-picked-off-2026 . Snippets only, practitioner claims unverified, no Polymarket US evidence.
## Risks
Sign unknown: in hot live markets mid may bounce back (reversion is where active_only earns). 60s markout is noisy at 1c ticks. Could just remove fills (like rv gate, rejected: worst run improved only because fills vanished). Judge per $100 vol AND total.
## Spec
- Diagnostic first (no code; MARKOUT_H already exists in bot.py): for base/active_only buys, bucket by sign of the PREVIOUS fill's 60s markout in the same market (<= -0.01, (-0.01,0), >=0). Report P&L and 300s markout of the NEXT fill per bucket, 50/50 file split. If next-fill mean in the bad bucket is not below the others by >= 0.5c, REJECT.
- Params (default off): mo_pause_s=0 (off), mo_h_s=60, mo_th=0.01. Rule: when a buy fill is mo_h_s old and (mid_now - fill_px) <= -mo_th, set market.no_buy_until = now + mo_pause_s (sell/flatten unaffected). Try mo_pause_s in {300,900,3600} x mo_th in {0.01,0.02}.
- Needs: per-market list of (fill_ts, fill_px) checked on each snap; mid from existing book snapshots.
- Expected: removes a share of the -13/-11 single-market losses (aec-atp-matalv-juafic etc.) at small gross cost. Accept only if TEST paired CI90 on active_only is not negative AND worst run improves with <40% of fills removed.
