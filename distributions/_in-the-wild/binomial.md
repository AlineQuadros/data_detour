::: {.callout-note icon="false"}
## 🏢 Seen in the wild

- **eBay** ranks search results partly by sales per impression. The trouble: one sale in three impressions makes an item look like a superstar. They model sales as Binomial, let each item's p vary according to a Beta distribution, and note that the result "is just the beta-binomial distribution". The smoothed rate (sales + α) / (impressions + γ) pulls small samples towards the average. It's the same idea as [lumpy data](#real-data-is-lumpy-overdispersion-again) below, applied to a product. [A Case Study in Empirical Bayes](https://innovation.ebayinc.com/stories/a-case-study-in-empirical-bayes/)
- **Spotify** needed confidence intervals for medians and 90th percentiles in huge A/B tests. Which row of the bootstrapped sample lands on the q-th quantile turns out to be "very well approximated by a Bin(N+1,q) distribution for large N", so they read the interval straight off the Binomial instead of resampling. [Comparing Quantiles at Scale in Online A/B Testing](https://engineering.atspotify.com/2022/3/comparing-quantiles-at-scale-in-online-a-b-testing)
:::
