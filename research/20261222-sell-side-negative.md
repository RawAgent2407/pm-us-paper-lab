# sell-side repricing: NEGATIVE result (do not spend Analyst time unless spec 1 changes the picture)
Status: Researcher prototype only (34 files, halves, no CIs). Script research/20261222-scripts/sell_buy_reprice.py.
## Tested
- `sell_frac` f: sell at bid+0.001 + f*(ask-bid-0.002) instead of ask-0.001 (faster exits, less stuck inventory). f=0.5: base -144/-180, active_only -74/-44 (control -6/+38), champion -61/+13 (control -39/+124); f=0: worse still. Selling cheaper loses the spread and does not cut flatten fees enough.
- Wider ask: ask-0.001 + 0.01 / 0.02 (alone): active_only +20/+46, champion -21/-1, base unchanged-bad; combined with bid depth 0.02 it lowers P&L vs depth alone (ao TEST 140 -> 102 -> 63). So sells at the top of the ask are already the right place.
## Reading
The leak is on the BUY side (what we hold when the market moves), not the sell price. Priority queue puts quote-bid-depth first. Unverified: no queue credit in these runs, same caveats as spec 1.
