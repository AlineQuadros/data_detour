::: {.callout-note icon="false"}
## 🏢 Seen in the wild

- **Airbnb, Microsoft and friends** run thousands of A/B tests, and people keep reading p = 0.05 as "5% chance this is a fluke". That flips the conditional. A paper by Kohavi, Deng and Vermeer runs the numbers the right way round: in Airbnb search, where only about 8% of experiments succeed, they put the chance that a significant win is false at **26.4%**. [A/B Testing Intuition Busters](https://airbnb.tech/wp-content/uploads/sites/19/2025/10/ABTestingIntuitionBusters.pdf) (see [the calculation](#the-same-trap-in-ab-tests) below)
- **Stripe** scores card payments with a fraud probability and blocks the risky ones. Its guide defines precision as "the fraction of transactions we block that are actually fraudulent" and recall as "the fraction of all fraud that is caught by our policy". Same overlap, two different denominators. [A primer on machine learning for fraud detection](https://stripe.com/en-gb-us/radar/guide)
- **Paul Graham** helped make Bayesian spam filters popular in 2002 by "mapping each token to the probability that an email containing it is a spam", then combining the most telling tokens with Bayes' rule. [A Plan for Spam](https://www.paulgraham.com/spam.html)
:::
