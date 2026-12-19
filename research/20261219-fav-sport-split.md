# Fav arms: per-sport diagnostic, then sport-specific thresholds
Priority 3 (ease: easy as report; arm change small). Status: UNTESTED; high snooping risk.
## Idea
x_fav80/85/90 pooled over sports: Run 21 +6.03/+4.51/+2.87 on 7 fills each (still <<100). A single threshold treats NBA (big comebacks, 20pt lead overcome ~5% in 2017-24 vs ~3% in 1996-2016 per one dashboard), football (scoring is discrete, late leads stickier) and tennis/UFC (single events decide) identically. Report outcome by sport before any threshold per sport.
## Sources (all unverified secondary)
- NBA comeback rates by deficit, rising over time: https://nba-comeback-dashboard.github.io/analysis/20_is_new_18.html ; https://www.espn.com/nba/story?id=45406830 (Indiana 2025 comebacks from <=2.1% model odds; models lag the league)
- Skeptical: unsourced 'under 0.1% in last 5 min' claim at https://courtvision-five.vercel.app/stats/comeback-probability (do NOT rely on it)
## Spec (Analyst)
- Step 1 (report only, no param): in research_fav.py add group-by sport token (slug.split('-')[1], e.g. nba/nfl/cfb/atp) of: games, entry price mean, wins, losses, open, P&L at fav_th 0.80. Expect most cells <5 games; say so and stop if so.
- Step 2 only if >=15 games in a sport: `fav_th_by_sport` default {} (off), e.g. {"nba":0.85}; entry requires price >= fav_th_by_sport.get(sport, fav_th). Judge on later half only.
## Expected effect
Fewer upset-exposure games in high-variance sports; reduces per-game loss tail slightly. Mostly informational now; real answer needs resolution outcomes (DATA.md blocker).
## Risks
Tiny n; sport split of 7-20 games is noise. Do not promote.
