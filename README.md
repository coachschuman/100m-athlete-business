# 100m Athlete Business — Online Models Experiment

This repo runs a structured experiment to pick the most promising online
business for the Schuman / 100m-athlete brand, then scaffolds a v1 site for
the winner.

## Layout

```
experiment/
  ideas.py        # 8 candidate businesses with priors (TAM, conv, CAC, margin, etc.)
  run.py          # Monte Carlo: 20k draws per idea, ranked by composite score
  results.json    # Output of the latest run (regenerate with `python3 run.py`)
site/
  index.html      # Landing page for the winning idea
  styles.css
  main.js
```

## The eight candidates

1. Sprint Speed Course (digital, 12-week)
2. Coach Certification (online cohort + cert)
3. Combine Prep Program (40-yd / pro day)
4. Monthly Speed App (subscription)
5. In-Person Speed Camps (booking site)
6. Branded Spikes & Resistance Gear (DTC)
7. Parent + Coach Membership Community
8. AI Sprint Video Analysis (SaaS)

Priors and assumptions live in `experiment/ideas.py` — edit them, re-run, and
the ranking updates.

## Scoring model

For each idea we run a 20k-sample Monte Carlo on noisy inputs and compute:

- year-1 customers, revenue, contribution margin (P10 / P50 / P90)
- LTV, LTV/CAC, CAC payback months
- probability of year-1 profit

The composite score weights: 45% P50 contribution margin, 20% LTV/CAC,
15% founder fit, 15% moat, −5% competition.

## Result

**Winner: Coach Certification (online cohort + cert)**

- P50 year-1 contribution margin: **$170K**
- Probability of year-1 profit: **100%**
- LTV / CAC: **7.6x**
- CAC payback: **2.1 months**

The high-ticket cohort beats the digital course on contribution margin and
beats the membership / app on payback. It plays directly to Schuman's
authority moat — the single highest-leverage asset on the team.

## Running the experiment

```sh
cd experiment
python3 run.py
```

No third-party dependencies — pure stdlib.

## Viewing the site

```sh
cd site
python3 -m http.server 8000
# open http://localhost:8000
```
