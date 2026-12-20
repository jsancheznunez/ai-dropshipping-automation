# Example prompts for the orchestrator

These prompts get several experts to work together. The `orchestrator` gathers their input and returns one combined answer. Start each one with "Use the orchestrator to…", or run `claude --agent orchestrator` and paste the rest. See [CLAUDE.md](../CLAUDE.md) for how the team works.

## Start simple

```text
Use the orchestrator to tell us if selling a $12 phone stand for $29.99 is a good idea.
```

The orchestrator will likely ask the unit-economics analyst whether the margin holds up, the customs advisor what duty applies, and the product research analyst whether there's real demand.

## Multi-expert prompts

### 1. Launch a product end to end

```text
Use the orchestrator to decide whether we should launch a portable LED face mask sourced from CJdropshipping in China. The product costs $14, DDP shipping is quoted at $7, and we'd sell it at $59 on Shopify with Meta and TikTok ads. Should we test it, and if so, what's the plan for price, supplier checks, product page, the first three ad concepts and a test budget?
```

Likely experts: product research, unit economics, trade & customs, sourcing, legal (an LED mask may count as an FDA-regulated device if it makes skin claims), creative strategist, ad policy, Meta ads.

### 2. Pick a channel for one SKU

```text
Use the orchestrator to tell us whether a pet hair remover roller should go on TikTok Shop, Shopify with TikTok ads, or both. Today it ships from China in 8–12 days, and CJ offers a US warehouse at $1.20 more per unit. Compare margins under each option, including TikTok Shop fees and affiliate commission, and say whether we can meet TikTok Shop's dispatch rules.
```

Likely experts: TikTok specialist, logistics & fulfillment, unit economics, sourcing, creator partnerships.

### 3. Fix a failing launch

```text
Use the orchestrator to diagnose our first week. We spent $600 on Meta Advantage+ with a 1.9% CTR, 4% add-to-cart rate and 0.6% conversion rate, at $46 cost per purchase. Shopify shows 9 orders but Meta reports 14, and two customers have already opened "item not received" disputes. What's going wrong, and what should we change before spending more?
```

Likely experts: Meta ads, analytics & attribution (the 9 vs 14 gap), conversion optimization, customer experience, payments risk (disputes and the risk of Shopify holding back payouts).

### 4. Review an AI-made ad before it runs

```text
Use the orchestrator to review this AI-avatar video script for a posture corrector before we run it on TikTok and Instagram: "I had back pain for years — after two weeks with this, it's gone. 50% off today only." Tell us what's non-compliant, rewrite it so it still sells, and list the disclosures and labels it needs on each platform.
```

Likely experts: ad policy & AI disclosure, legal (fake-testimonial rule, medical claims, "today only" pricing), copywriter, creative strategist.

## Tips for good results

- **Give real numbers** (cost, shipping, price, spend, rates). The finance and customs experts can then calculate instead of assuming.
- **Name the decision you need** ("test or not", "which channel", "what to change"). The combined answer is shaped around it.
- **Check "Experts consulted"** at the end of the answer to see who was brought in.
- **Name an expert in your prompt** to make sure it's included, e.g. "…and include the tax advisor".
