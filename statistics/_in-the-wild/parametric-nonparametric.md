::: {.callout-note icon="false"}
## 🏢 Seen in the wild

- **Uber** keeps both kinds in its A/B testing platform. Welch's t-test is the default for continuous metrics such as completed trips. For skewed data there is the Mann-Whitney U test, which in their words "requires weaker assumptions than the t-test and performs better with skewed data". [Under the Hood of Uber's Experimentation Platform](https://www.uber.com/blog/xp/)
- **Spotify** wanted intervals for medians and other quantiles in very large A/B tests. The bootstrap is the natural non-parametric answer, but resampling is slow. They worked out a shortcut that skips it. In their benchmark with 2,000 observations, the time fell from 1,821 to 2.2 milliseconds. [Comparing Quantiles at Scale in Online A/B Testing](https://engineering.atspotify.com/2022/3/comparing-quantiles-at-scale-in-online-a-b-testing)
- **RAG**, the trick behind chatbots that look things up in your documents, was introduced in exactly these words. The 2020 paper describes "models which combine pre-trained parametric and non-parametric memory". The language model is the parametric memory, with a fixed set of weights. The searchable index of documents is the non-parametric one: add documents and it grows, with no retraining. [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
:::
