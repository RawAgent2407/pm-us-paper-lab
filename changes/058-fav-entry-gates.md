# 058 fav entry gates (fav_max cap, entry spread gate)
Status: REJECTED (no code)
Author: analyst   Date: 2026-12-24 12:30 UTC   Touches: none (prototype wraps Engine._fav in changes/058-fav-entry-gates.py)   Paper-only: yes

## 1. Problem (is this change NEEDED?)
Money-makers x_fav80/85/dip: TEST (22 newest files) f85 +5.1, f80 -4.1, dip +16.8; worst single run -7.0 / -6.6 / -2.3. 42-45 fills each (<100 units, high bar). Loss-cutting idea after 057 (stops rejected): filter entries instead. (a) cap the price paid (fav_max 0.90-0.97, existing param), (b) skip entry while ask-bid spread > 2/3/5c (thin book; wait for tight spread). Source: WAR ROOM loss-cutting mandate; thin-game skip.

## 2. Change (exactly what)
Prototype only. fav_max via params (existing), spread gate via wrapper. No bot.py/arms.json change; existing arms untouched.

## 3. Evidence
44 rec files, 22 train / 22 test by time, 21 variants + 3 controls, paired 90% bootstrap (output: changes/058-output.txt). No tuning on test; all variants reported.
- fav_max: dTEST f85 +0.03..+0.78, f80 same, dip exactly 0 (never above 0.85 cap). Worst run unchanged. Inert.
- spread gate: f85 spr2 +5.7 [-1.1,+18.2], spr3 +5.6 [-0.6,+17.2], spr5 +0.1; f80 spr2 -0.1, spr3 0.0, spr5 +0.6; dip +0.4..+0.6 CI barely >0 (+0.1,+1.2), worst run -2.33 -> -1.95. Same fill counts, so effect is only entry timing (first tight-spread tick). The f85 gain is CI-spanning and does not replicate on f80 (same entry logic, 0.05 apart threshold) = one or two games. TRAIN change +2.2 f85, +0.2 f80, -0.8 dip: no consistent sign.
- Verdict: INCONCLUSIVE/noise, at most <$1 on dip. Not worth a param and arm slot (13/14).

## 4. Alternatives considered
- Do nothing (chosen).
- Ship spr2 as x_fav85_spr: rejected, CI spans 0 and f80 shows no effect (multiple testing, 21 cells).
- Longer data: re-test when fav fills >= 100 per arm.

## 5. Risks and rollback
Nothing shipped.

## 6. Independent cross-check (SKEPTIC)
Pending: re-run changes/058-fav-entry-gates.py (args main_repo databranch_dir).

## 7. Decision (MANAGER)
Pending (no action needed).
