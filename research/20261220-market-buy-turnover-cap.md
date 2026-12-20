# Per-market cumulative buy cap (turnover cap) for active_only / base
Idea: worst markets (cfb-kenest-tulsa -11.6, aec-atp-leoros -9.6, nba-tor-cha -5.3) are where the bot kept recycling inventory: max_pos_usd caps the position but not how many times it re-buys. Cap total BUY dollars per market per run. Unlike mkt_stop (marks), rt_loss_lock (realized loss) and ladder (price), this keys on pure activity, so it needs no loss information and cannot fire after the fact.
Sources: inventory/exposure limits as a standard MM control (Market Making without Regret https://arxiv.org/pdf/2411.13993; Feil & Nendel https://arxiv.org/pdf/2607.17991 note inventory risk fades near 0/1); search snippets only; nothing platform-specific verified.
Why it might work: more turnover in one market = more exposure to the same informed flow; winners are spread over many markets (2-3 live games per run drive gains, so the cap must not truncate those; check).
Risks: winners may be exactly the high-turnover live games (live price band, elapsed cutoff and extreme band were all rejected because winners sit there). Plausibly a null or negative; run the diagnostic first.
SPEC (Analyst):
- Diagnostic (no code): per run x market, buy $ vs P&L; table P&L by turnover decile and share of total P&L from top-5 turnover markets. If top-turnover markets are net positive on TRAIN and TEST, REJECT.
- param mkt_buy_cap_usd default 0 (off); Engine keeps buy_usd[slug]; allowed buys False once buy_usd >= cap; exits unaffected.
- grid {20,40,80} on active_only and base; judge TEST paired CI90, worst run, ex-top-3 markets.
- Data: existing fills from replay.
Expected: base +$3-10 if the loss tail is turnover-driven; active_only likely negative. Ship only if base improves and active_only is not hurt.
