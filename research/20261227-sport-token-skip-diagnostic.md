# Sport-token skip (`skip_sports`): per-sport P&L split of the winners (diagnostic; weak, in-sample)
Pass 42, 2026-12-27. Status: LOW. In-sample list; adds little on top of #1. Scripts: 20261222-scripts/pass42_proto.py (SPORT split lines in p42_*.txt), pass42b_sport.py, p42b_*.txt.
## Finding
Second slug token (aec-<TOKEN>-...). x_ao_newlow300, TRAIN/TEST per file-half, qc1: negative in BOTH halves: nhl (-6.0,-5.6), btc (-3.5,-4.2), atp (-1.1,-6.4), ucl (-1.2,-5.3), epl (0,-5.7), itfwo (+0.2,-5.1), lal (0,-3.5); profit comes from nfl (+10/+69), nba (+87/+13), boxing (0/+78). cfb flips sign (+20/-21.5): that is the run-55/56 CFB loss, so a cfb skip is NOT supported (skip cfb alone: thirds +68/-30/+151, no gain). Soccer/tennis/hockey/btc negative in both halves is consistent with fast in-play information jumps, but this is hypothesis.
## Spec
- `skip_sports` list default [] (like skip_prefix but on token index 1 of the slug); try [nhl,atp,ucl,epl,itfwo,lal,btc].
## Own result
- x_ao_newlow300: qc1 +105/+94 -> +133/+110, qc .25 +68/+41 -> +82/+56; with asklow 300 on top: +163/+144 -> +150/+168 at qc1 (i.e. +11 total: nothing). active_only qc1 +85/+28 -> +93/+48.
- Token list was picked from the same 56 files; ~12 liquid tokens, P(both halves negative by chance) = 25% each so ~3 expected by luck, 7 observed. Not enough to trust.
## Priority: LOW. Do not implement as an arm; instead re-run the split on files recorded after run 56 and only act on tokens negative again.
