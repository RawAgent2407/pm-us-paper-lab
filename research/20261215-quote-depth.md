# Quote depth: join/step behind best bid instead of improving it
Priority 3 (one param, zero data change).
## Idea
Strategy bids bid+0.001 (price improvement), the first to fill on any print through. Lit research: queue-front orders are filled whenever price moves against them; placing at second-best shields from adverse moves (RL study, snippet only).
## Sources
- Limit Order Strategic Placement with Adverse Selection Risk: https://arxiv.org/pdf/1610.00261 (equities)
- Market Maker's Dilemma: https://arxiv.org/html/2502.18625v2
Unverified for Polymarket US.
## Why it might work here
Paper fills on any print <= our bid; a deeper bid only fills on larger sell-offs (where bounce potential exists) but earns more per share. Trade-off is fills vs edge; the sim has no queue so deeper quote = strictly fewer fills.
## Risks
Sim credits no queue position, so deeper quotes look worse for fills than reality may be; fewer fills = more underpowered.
## Spec
- `bid_depth_ticks` default 0 (current: bp=bid+0.001). Rule: bp = round(bid - depth*0.01 + (0.001 if depth==0 else 0),3); symmetric `ask_depth_ticks` for SELL (ap = ask + depth*0.01). Try bid depth {1,2}, ask depth {0}. Guard bp>=0.01.
- Data: existing rec.
- Expected: fills fall 40-70%; P&L/$100 volume should rise if adverse selection is real; total P&L ~0.
