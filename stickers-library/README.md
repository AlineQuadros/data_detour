# Mascot stickers

Cut from Aline's mascot sheets. Transparent PNGs, designed to sit on the cream infographic background (#f4e9d8). Copy a sticker into the folder of the page that uses it.

| Sticker | Detour | Character |
|---|---|---|
| fish (distributions/stickers/fish-*.png) | Poisson | The Event Counter |
| coin-binomial.png | Binomial | The Trials Champion |
| owl-normal.png | Normal | The Symmetry Sage |
| dice-uniform.png | Uniform | The Fair Player |
| hourglass-exponential.png | Exponential | The Waiting Expert |
| turtle-geometric.png | Geometric | The First-Success Seeker |
| whale-chisquared.png | Chi-squared | The Variability Explorer |
| ram-t.png | t-distribution | The Small-Sample Guide |
| penguin-bernoulli.png | Bernoulli | The Yes-or-No Specialist |
| peacock-lognormal.png | Log-normal | The Multiplier. Its tail's outline is a real log-normal curve: steep rise, long fan to the right. |
| puffer-negbinomial.png | Negative Binomial | The Poisson, Puffed Up. The Poisson fish's cousin: same average, more variance. |
| magnifier-conditional.png | Conditional probability | The World Shrinker. Zooms in on the cases that match what you know. |
| seesaw-expectation.png | Expectation and variance | The Balance Keeper. The five coins sit at €10, €20, €30, €40 and €100, and the seesaw balances at their mean, €40. |
| octopus-nonparametric.png | Parametric vs. non-parametric | The Shape Shifter. Holds a ruler (the shape you fix in advance) and a bendy string (the shape the data decides). |

Caption fixes for when these are used on pages:
- The sheet says "Data Science 101". The site is now Data Detour.
- Chi-squared is the sum of squared *standard normal* variables (k of them gives k degrees of freedom), not just "squared deviations". It shows up as the distribution of the scaled sample variance and of goodness-of-fit statistics.
- Exponential: "time until the next event" is right, for a Poisson process with a constant rate.
- t-distribution: heavier-tailed than the Normal, and it approaches the Normal as degrees of freedom grow.

The magnifying glass, the seesaw and the octopus are hand-written SVG (src/magnifier-conditional.svg, src/seesaw-expectation.svg, src/octopus-nonparametric.svg), rendered to PNG the same way as the peacock.

The peacock and the pufferfish were drawn as code rather than cut from a sheet. The sources are in src/: edit peacock-lognormal.py or puffer-negbinomial.py, run it to write the SVG, and render the SVG to PNG (any browser screenshot with a transparent background works).
