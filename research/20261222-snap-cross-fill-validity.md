# snap_cross_fill: how much sim P&L comes from fills with NO trade print (book-cross in Paper.on_snap)?
Status: spec (pass 20). Priority: validity gate for active_only/base winners, complements queue_credit (20261220), adds no alpha.
## Finding from code (bot.py Paper.on_snap)
BUY fills when snap.ask <= o.price (full qty), SELL when snap.bid >= o.price (full qty, min held). No print is required: a one-tick ask dip (quote flicker, stale or momentary book, rec polling) fills our whole order at our price. 20261220-fill-queue-credit measured only print fills; this path is separate and gives FULL-size fills. In live trading a crossed book means a real taker traded against us only if the book actually matched; a displayed ask touching our bid for one snapshot, with no print, is not a fill.
## Spec
Param `snap_fill` default 1 (current). Values: 1 = current; 0 = disable snapshot-cross fills (prints only); 2 = require a trade print in that slug within snap_fill_win_s (30) seconds at price <= our price (buy) / >= (sell) before filling.
Engine: Paper needs last_trade_t/price per slug (Engine.trade already sees prints). Variants {1,2,0} x win {10,60}.
Needs: rec b + t rows (present). Run on base, active_only, no_live_active, champion, x_fav* (fav uses taker so should be identical = sanity check).
Diagnostic first: count fills by path (print vs snap) per arm and $ P&L from each path (log event=fill with path tag). If snap-path P&L share < 10% => inert, close it.
Expected effect: removes phantom P&L only. Decision rule: if active_only P&L falls >50% under snap_fill=2, flag ao as sim-fragile to the Manager (do not promote on replay evidence).
Risks: b-row cadence (~seconds) means short real quotes are missed; mode 0 is an upper-bound pessimism.
