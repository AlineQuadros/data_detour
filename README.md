# Data Detour

**The concepts worth revisiting.** A scenic route back to the probability, statistics and machine learning ideas that data scientists use every day and forget every year. Each detour covers the intuition, where it matters on the job, the traps, the math, and an interactive chart.

Built with [Quarto](https://quarto.org).

## Sections
- **Probability Detours** (`distributions/`): distributions, random variables, probability
- **Statistics Detours** (`statistics/`): hypothesis testing, confidence intervals, estimators
- **Model Detours** (`ml/`): regression, machine learning, evaluation

## Build locally
```bash
pip install -r requirements.txt
quarto preview
```

Mascot stickers live in `stickers-library/`. Ideas for later are in `BACKLOG.md`.

## Publishing
Every push to `main` renders the site and deploys it to GitHub Pages (`.github/workflows/publish.yml`). The site lives at https://alinequadros.github.io/data_detour/.
