# How to talk to your experts

You have 25 expert advisors, plus an orchestrator that leads them and a meta-agent that maintains the team (see [`expert-roster.md`](expert-roster.md)). You can ask questions in two ways:

| You want… | Ask… | Example |
|---|---|---|
| One answer from one specialist on a narrow question | **One agent** | "What duty does a plastic phone stand from China pay?" |
| One combined answer that weighs several specialties | **The whole team**, through the orchestrator | "Should we sell a $12 phone stand for $29.99?" |

When in doubt, ask the whole team. The orchestrator picks which experts to bring in, so you don't have to know who covers what.

---

## 1. Ask one specific agent

### Option A: @-mention the agent (simplest)

Type `@agent-` followed by the agent's name, then your question:

```text
@agent-trade-customs-advisor What duty would a plastic phone stand from China pay in December 2026?
```

```text
@agent-unit-economics-analyst Our landed cost is $11 and we want to sell at $34.99. What is our break-even ROAS?
```

```text
@agent-ad-policy-compliance-specialist Can we say "relieves back pain in 7 days" in a TikTok ad for a posture corrector?
```

### Option B: Name the agent in plain words

Claude routes the question to that agent:

```text
Use the sourcing specialist to compare CJdropshipping and Zendrop for a pet hair remover.
```

```text
Ask the Shopify store architect which plan and theme we should start with.
```

### Option C: Start a whole session as that agent

Every message in the session goes to that expert:

```bash
claude --agent tiktok-specialist
```

### Which agent should I ask?

| Your question is about… | Ask |
|---|---|
| Is this business, niche or channel worth it? | `ecommerce-strategy-advisor` |
| Project plan, milestones, what's next | `engagement-manager` |
| Finding or scoring products | `product-research-analyst` |
| Margins, pricing, break-even ROAS | `unit-economics-analyst` |
| Choosing or vetting suppliers | `sourcing-specialist` |
| Tariffs, duties, HTS codes, de minimis | `trade-customs-advisor` |
| Shipping times, tracking, US warehouse (3PL) | `logistics-fulfillment-advisor` |
| Shopify setup, theme, apps | `shopify-store-architect` |
| Why visitors don't buy, A/B tests | `conversion-optimization-specialist` |
| Product pages, ad copy, emails, brand voice | `brand-copywriter` |
| Ad angles, hooks, scripts, creative tests | `creative-strategist` |
| Making AI videos (HeyGen, Veo, voice) | `ai-video-producer` |
| Facebook and Instagram ads | `meta-ads-specialist` |
| TikTok ads, organic TikTok, TikTok Shop | `tiktok-specialist` |
| Influencers, UGC, affiliates | `creator-partnerships-specialist` |
| Email and SMS (Klaviyo) | `retention-marketing-specialist` |
| Tracking, attribution, KPIs | `analytics-attribution-specialist` |
| Support, returns, refunds | `customer-experience-advisor` |
| Payment processors, reserves, chargeback ratios | `payments-risk-advisor` |
| FTC rules, product safety, IP, privacy | `legal-regulatory-advisor` |
| Ad policies and AI-content labels | `ad-policy-compliance-specialist` |
| LLC, EIN, sales tax, bookkeeping | `tax-accounting-advisor` |
| Designing the AI agent team | `ai-agent-architect` |
| APIs, MCP servers, webhooks | `integrations-engineer` |
| Spend caps, approvals, AI safety | `ai-governance-advisor` |

The full job descriptions are in [`expert-roster.md`](expert-roster.md) §1.

---

## 2. Ask the whole team

The **orchestrator** is your lead consultant. It reads your question, decides which experts to bring in, has them work in parallel, checks their answers against each other, and returns **one** combined answer. That answer covers the bottom line, the key numbers, where the experts disagree and the call it made, the risks, the decisions left to you, and which experts it consulted.

### Option A: Start a session as the orchestrator (recommended)

```bash
claude --agent orchestrator
```

Then ask your questions in plain words:

```text
Is selling a $12 phone stand for $29.99 a good idea?
```

```text
We have $3,000. Should we launch a heated eye massager on Meta or TikTok Shop first?
```

### Option B: Ask from a normal session

```text
Use the orchestrator to decide whether we should test a heated eye massager on TikTok Shop.
```

```text
@agent-orchestrator Our first Meta campaign spent $400 with 2 sales. What went wrong and what do we do next?
```

### Important: where the full team works

The orchestrator calls the experts as subagents. Some environments only allow one level of subagents; one example is a Claude Code cloud session with `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH=1`. There, Option B runs the orchestrator, but the orchestrator **can't call the experts** and answers from `docs/` alone. Check the end of its answer: it says "Experts consulted: None."

- **Best fix:** use Option A (`claude --agent orchestrator`). The orchestrator then runs as the main session and can always call the experts.
- **Workaround:** ask Claude to "consult the unit economics analyst, trade & customs advisor and product research analyst in parallel and combine their answers". The main session then calls the experts directly.

### Tips for good team questions

- **Give the numbers you have:** product cost, price, budget, the platform, the results so far.
- **Say what decision you need:** "go or no-go", "which channel first", "what to fix".
- **Name experts you want included** if you care: "…and include the legal advisor".
- **Paste the material** if you want a review: an ad script, a product page, a supplier quote.

More ready-made team questions are in [`example-prompts.md`](example-prompts.md).

---

## 3. Other ways to get help

- **Run a skill directly:** type `/` and the skill name, for example `/unit-economics` or `/customs-and-landed-cost`. This gives you the method without an agent.
- **Change the team:**
  ```text
  Use the meta-agent to add a Marketplace (Amazon) specialist.
  ```
- **Check that the team is wired correctly** after any change:
  ```bash
  python3 .claude/skills/agent-authoring/scripts/validate_team.py
  ```

## Remember

- The experts **advise only**. They can read and research, but they never spend money, create accounts, place orders or publish anything. You make those decisions.
- Legal, tax, customs and payments answers flag issues. A licensed US attorney, CPA or customs broker makes the final call.
- Facts are dated **December 2026**. Tariffs, fees and platform rules change often; see "dates to re-check" in [`README.md`](README.md).
