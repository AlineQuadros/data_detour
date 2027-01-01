# Distribution Field Notes: nice-to-have list

## From Aline
- [ ] **Plain-English captions for equations.** Put a small line under every equation that reads it aloud, e.g. under P(X = k) = λᵏe^(−λ)/k!: "The probability that the count X equals exactly k is…". (Note: P(X = k) reads "X **equals** k", not "given k". "Given" is the vertical bar in conditional probability, P(A | B).)
- [ ] **Nicer diagrams and flowcharts.** Style the mermaid charts to match the theme (cream, orange, blue, ink, Anton labels, rounded sticker nodes), or redraw the key ones as custom SVG.
- [ ] **Glossary tooltips.** Hover or tap explanations for jargon such as GLM, log link, offset/exposure, AIC, overdispersion and MLE. One shared glossary file, reused on every page.
- [ ] **Shareable mini infographic.** A compact, square or portrait version of each page's hero (1080×1350 for LinkedIn) as a PNG, with a credit and a link back to Aline's site.

## Suggested additions
- [ ] **Real-world examples for planned pages.** Verified company-blog links for Exponential, Uniform, Chi-squared and t are in the project's research/real-world-examples.md. They are already on the "Detours in the Wild" gallery and quiz (in-the-wild/examples.yml). When each page ships, set its `page:` there and add a `distributions/_in-the-wild/<name>.md` block.
- [ ] **"Test yourself" questions** now live on one page (tests.qmd), grouped by detour. The "Who made this data?" game (who-made-this-data.qmd) is the first interactive one. Next for it: cases where the penguin, owl and peacock are guilty.
- [ ] **Remaining distribution pages:** Bernoulli, Binomial, Normal, Log-normal and Negative Binomial are done. Still to do: Exponential, Gamma.
- [x] **Log-normal mascot sticker.** Peacock (stickers-library/peacock-lognormal.png) on the Detour No. 5 hero and social card.
- [ ] **Map bubbles for Log-normal, Negative Binomial, Expectation and variance, and Parametric vs. non-parametric.** The illustrated map has no spot for them yet, so Detours No. 5, 7, 9 and 10 are only in the trail list. Add them if the map is redrawn.
- [x] **Mascot stickers** cut for Normal, Binomial, Uniform, Exponential, Geometric, Chi-squared, t and Bernoulli (see stickers-library/README.md).
- [ ] **Dark mode** for the Playful theme.
- [ ] **Publish to GitHub Pages:** repo, a GitHub Action that renders Quarto, and a custom domain if wanted.
