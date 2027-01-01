::: {.callout-note icon="false"}
## 🏢 Seen in the wild

- **Amazon** researchers built DeepAR to forecast sales across huge catalogues, where a few products sell constantly and most barely sell at all. For count data like units sold, their network outputs the two parameters of a Negative Binomial instead of a single number, because "the negative binomial distribution is a commonly used choice". Their variance formula, μ + μ²α, is the one on this page with α = 1/r. [DeepAR: Probabilistic Forecasting with Autoregressive Recurrent Networks](https://arxiv.org/abs/1704.04110)
- **Shopify** tells merchants which customers are likely to come back. Each customer buys at their own rate, and the rates follow a Gamma distribution, which is the first [story](#the-story-behind-it) below. They fit "the BG/NBD (Beta Geometric / Negative Binomial Distribution) model", trained across more than 500,000 merchants in under an hour. [How Shopify Merchants can Measure Retention](https://shopify.engineering/how-shopify-merchants-can-measure-retention)
- **Epidemiologists** use it to describe superspreading. In Singapore's 2003 SARS outbreak, the estimated r (they call it k) was only 0.16: 73% of cases were "barely infectious", while 6% were "highly infectious". [Superspreading and the effect of individual variation on disease emergence](https://pmc.ncbi.nlm.nih.gov/articles/PMC7094981)
:::
