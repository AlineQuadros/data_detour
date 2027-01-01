::: {.callout-note icon="false"}
## 🏢 Seen in the wild

- **Spotify** uses the bootstrap to compare medians and other quantiles in A/B tests, because quantiles have no neat formula for their uncertainty. Resampling hundreds of millions of rows was too slow, so they worked out *which* sorted value ends up as the resampled quantile, and draw that directly. In their benchmark, an interval that took 1,821 ms with an ordinary Poisson bootstrap took **2.2 ms**. [Comparing Quantiles at Scale in Online A/B Testing](https://engineering.atspotify.com/2022/3/comparing-quantiles-at-scale-in-online-a-b-testing)
- **Google** data scientists describe a version for data spread over many machines. Instead of drawing rows, give every row its own random count from a [Poisson](../distributions/poisson.qmd) with mean 1. No machine needs to know how many rows the others have. [An introduction to the Poisson bootstrap](https://www.unofficialgoogledatascience.com/2015/08/an-introduction-to-poisson-bootstrap26.html)
- **Chatbot Arena** ranks AI models from people's votes between two anonymous answers. Its team described bootstrapping the votes to put confidence intervals around the ratings. [Chatbot Arena: New models & Elo system update](https://lmsys.org/blog/2023-12-07-leaderboard)
:::
