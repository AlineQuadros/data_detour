::: {.callout-note icon="false"}
## 🏢 Seen in the wild

- **Netflix** catches crashes and playback errors in new app releases within minutes, by comparing event counts between the old and the new version. They "model the point process as a time-inhomogeneous Poisson point process": λ changes with the time of day, which is the [bursty-data](#real-data-is-bursty-overdispersion) problem in real life. [Sequential A/B Testing Keeps the World Streaming Netflix, Part 2: Counting Processes](https://netflixtechblog.com/sequential-testing-keeps-the-world-streaming-netflix-part-2-counting-processes-da6805341642)
- **Lyft** modelled its marketplace for PrimeTime pricing with "riders opening the Lyft app according to a Poisson process", and drivers finishing rides after exponentially distributed times. A textbook queue, running in production. [Dynamic Pricing to Sustain Marketplace Balance](https://eng.lyft.com/dynamic-pricing-to-sustain-marketplace-balance-1d23a8d1be90)
- **Spotify** uses the Poisson as a trick, not as a model. In the "Poisson bootstrap", each row is repeated Poi(1) times, which makes confidence intervals for medians fast enough for A/B tests with hundreds of millions of rows. [Comparing Quantiles at Scale in Online A/B Testing](https://engineering.atspotify.com/2022/3/comparing-quantiles-at-scale-in-online-a-b-testing)
:::
