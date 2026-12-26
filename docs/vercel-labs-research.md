# Vercel Labs repositories for the dropshipping system

**Research date: 2026-12-26.** This ranks the 10 repositories in [github.com/vercel-labs](https://github.com/vercel-labs) that help most with four goals: find profitable products, create marketing videos, publish ads, and generate sales.

## Summary

- **Vercel Labs gives you parts, not a dropshipping system.** I found no repository that publishes ads to Meta or TikTok, scores product demand, connects to a supplier, or runs a Shopify store. Those jobs stay with the official Meta and TikTok MCP servers, Shopify's Admin API and the CJ API, as designed in [08 §2](08-ai-agent-architecture.md#2-integrations-per-function).
- **Start with three:** `agent-browser` (product and competitor research), `ai-cli` (image and video generation) and `mcp-handler` (your own profit and spend-cap tools). They are installable packages, work with the Claude-based team in this repo, and need no Vercel hosting.
- **Use the marketing-team template as a design to copy**, mainly for its approval gates. Adopting it whole means moving to Vercel's `eve` agent framework.
- **All 10 allow commercial use, with one catch.** `json-render` video output needs Remotion, which requires a paid company license for for-profit organizations with more than 3 employees.
- **Do not deploy the template apps as they are.** Their pinned dependencies carry known vulnerabilities (see [Test results](#test-results)).

## The 10 at a glance

| # | Repository | Goal it serves | Type | License | Stars |
|---|---|---|---|---|---|
| 1 | [agent-browser](#1-agent-browser) | Find products | Command-line tool | Apache-2.0 | 56,874 |
| 2 | [ai-cli](#2-ai-cli) | Create videos | Command-line tool | Apache-2.0 | 966 |
| 3 | [mcp-handler](#3-mcp-handler) | Publish ads safely | Library | Apache-2.0 ¹ | 720 |
| 4 | [marketing-team-eve-template](#4-marketing-team-eve-template) | Marketing content, email sales | Template app | MIT | 473 |
| 5 | [json-render](#5-json-render) | Create videos, dashboards | Library | Apache-2.0 ² | 20,219 |
| 6 | [reel0](#6-reel0) | Create videos | Template app | Apache-2.0 | 31 |
| 7 | [eve-data-analyst-template](#7-eve-data-analyst-template) | Know what is profitable | Template app | MIT | 10 |
| 8 | [workflow-builder-template](#8-workflow-builder-template) | Automate the pipeline | Template app | Apache-2.0 | 1,270 |
| 9 | [emulate](#9-emulate) | Test sales flows safely | Dev tool | Apache-2.0 | 2,172 |
| 10 | [just-bash](#10-just-bash) | Analyze product data | Library | Apache-2.0 | 4,560 |

¹ Declared in `package.json` and the README; the repository has no LICENSE file. ² Remotion, needed for video, has separate terms.

Ranking is a judgment: fit to the four goals first, then ease of adoption and license, then maturity. Stars were not decisive.

### How they fit together

| Stage | Vercel Labs part | What you still need |
|---|---|---|
| Find products | `agent-browser`, `just-bash` | Meta Ad Library, TikTok Creative Center and Google Trends data; the rubric in [01](01-product-research.md) |
| Check profit | `mcp-handler` exposing your margin formula | Duty and landed-cost inputs from [07](07-legal-tax-and-unit-economics.md) |
| Create videos | `ai-cli`, `json-render`, `reel0` | HeyGen for avatars; disclosure rules in [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules) |
| Publish ads | `mcp-handler` for caps and approvals | **Official Meta Ads and TikTok MCP servers**, plus human approval |
| Sell | `marketing-team-eve-template` (email, social) | Shopify store, Klaviyo or Resend, supplier API |
| Measure | `eve-data-analyst-template` | Orders, ad spend and costs loaded into Postgres |
| Automate and test | `workflow-builder-template`, `emulate` | Custom Shopify, Meta and CJ plugins |

---

## 1. agent-browser

**Purpose.** Gives an AI agent a real browser it can control from the command line.

**Main features**
- Returns pages as short text with a reference such as `@e1` for each element, which keeps token use low.
- Clicks, fills forms, takes screenshots, records, downloads files and compares pages.
- Keeps separate sessions, and an encrypted login vault so the model never sees passwords.
- Offers domain allowlists, action policies and confirmation prompts. **These are off by default.**
- Runs as an MCP server with `agent-browser mcp`, and supports cloud browsers such as Browserbase.

**Programming languages.** Rust (the tool); TypeScript (docs, dashboard, packages).

**Installation**

```bash
npm install -g agent-browser
```

```bash
agent-browser install
```

On Linux, use `agent-browser install --with-deps`. To add its skill to Claude Code:

```bash
npx skills add vercel-labs/agent-browser
```

**Commercial reuse**
- Research competitor stores: prices, offers, shipping promises, page structure.
- Test your own store daily: open a product page, add to cart, confirm the delivery date shows.
- Set `--allowed-domains`, `--action-policy` and `--content-boundaries`, because web pages can carry instructions aimed at your agent.
- **Never use it to log in to Meta Ads Manager or scrape Meta.** That puts the ad account at risk ([08 §7](08-ai-agent-architecture.md#7-platform-terms-that-constrain-automation)). Check each site's terms first.

## 2. ai-cli

**Purpose.** Generates images, video, speech and text from the terminal, using many models through one API key.

**Main features**
- `ai image`, `ai video`, `ai audio speak`, `ai audio transcribe` and `ai text`.
- Image-to-video: turn a product photo into a moving clip.
- Runs several models at once so you can compare results.
- Controls for aspect ratio, duration, resolution, seed and reference images; what works depends on the model.
- `ai decide` returns yes/no, category or score answers as JSON. `ai mcp` exposes it to agents.

**Programming languages.** TypeScript.

**Installation.** Needs Node.js 22+ and a paid Vercel AI Gateway key.

```bash
npm install -g ai-cli
```

```bash
ai login
```

Example with a real product photo:

```bash
ai video -i product.png "slow push-in, soft studio light" --aspect-ratio 9:16 --duration 5 -o hook-01.mp4
```

**Commercial reuse**
- Produce b-roll and several opening hooks per product from your own photos.
- Pre-screen ad copy with `ai decide` before human policy review.
- Log model, prompt and cost for every asset. Generation is billed per use, so set a budget.
- The video must show the product accurately. Add the AI labels required in [03 §5](03-ai-video-creation.md#5-ai-labels-ftc-and-likeness-rules).
- The tool's license does not cover the output: check the terms of each model you use.

## 3. mcp-handler

**Purpose.** Turns your own functions into an MCP server, so Claude and other agents can call them as tools.

**Main features**
- Works in Next.js, Nuxt, SvelteKit, Hono and other frameworks using standard web requests.
- Supports the 2026-07-28 MCP specification and older 2025 clients from one handler.
- Verifies access tokens with `withMcpAuth`, including required scopes.
- Validates inputs with Zod; adds OpenTelemetry tracing.

**Programming languages.** TypeScript.

**Installation.** Needs Node.js 20+.

```bash
npm install mcp-handler@^2 @modelcontextprotocol/server@^2 zod@^4
```

**Commercial reuse.** This is the best place for your private business logic. Suggested tools:

| Tool | What it does |
|---|---|
| `calculate_unit_economics` | Returns margin and break-even ROAS from [07 §8](07-legal-tax-and-unit-economics.md#8-unit-economics-model-and-pricing-rules) |
| `score_product` | Applies the 100-point rubric |
| `request_ad_spend` | Checks the daily cap and records a request for human approval |
| `get_cj_shipping_quote` | Wraps the supplier API and keeps its key on your server |

- Turn authentication on (`required: true`) and replace the sample token check in the docs, which only tests a prefix.
- Enforce caps in code. An approval tool only protects you if agents cannot reach the ad platform by another route.

## 4. marketing-team-eve-template

**Purpose.** A ready-made team of marketing agents: one lead and five specialists.

**Main features**
- Specialists for product marketing, long-form content, social media, SEO and email.
- Works in Slack or a terminal; writes to Notion, Typefully (social posts) and Resend (email).
- **Pauses for approval** before sending email, scheduling posts or deleting.
- Limits the email agent to 47 of about 85 Resend tools.
- Shared brand document, per-person memory, and tests that run without calling a model.

**It does not run paid ads.** The README only shows how to connect a separate paid-ads agent.

**Programming languages.** TypeScript, plus Markdown for agent instructions.

**Installation.** Needs Node.js 24, pnpm, and accounts for Vercel, Slack, Notion, Resend and Typefully. The README's one-click Deploy button sets up most of this. For local work, after deploying:

```bash
git clone https://github.com/vercel-labs/marketing-team-eve-template.git
```

```bash
cd marketing-team-eve-template && pnpm install
```

```bash
vercel link && vercel env pull
```

```bash
pnpm dev
```

**Commercial reuse**
- **Recommended:** copy its patterns into the existing Claude team: self-contained briefs, one owner for the brand document, approval lists per tool, offline tests.
- **Alternative:** deploy it for organic social and email, and replace the software-company examples with product pages, offers and abandoned-cart emails.
- `eve` can be self-hosted on Node with Postgres and Docker ([eve docs](https://eve.dev/docs/guides/deployment)). This template also uses Vercel Connect and Vercel Blob, which you would need to replace.
- The default model is Opus-class for every agent. Test cheaper models for simple roles.

## 5. json-render

**Purpose.** Lets AI build interfaces, videos and emails from components you approve, instead of writing free-form code.

**Main features**
- The AI returns JSON limited to your component list, so output stays predictable.
- One approach for React, Vue, Svelte, Solid and React Native.
- `@json-render/remotion` turns a JSON timeline into video with title cards, images, text overlays, transitions and audio tracks.
- Separate packages for email, PDF, images and Slack messages; 36 ready-made shadcn/ui components.

**Programming languages.** TypeScript; some Svelte and Swift.

**Installation.** For interfaces (React 19 and Zod 4):

```bash
npm install @json-render/core @json-render/react react@19 zod@4
```

For video:

```bash
npm install @json-render/remotion @json-render/core remotion @remotion/player zod
```

**Commercial reuse**
- Build one branded 1080×1920 ad template. AI changes the hook, benefit and price; the layout stays fixed.
- Assemble `ai-cli` clips with captions and the AI disclosure in a fixed, safe position.
- Build a profit dashboard whose charts the AI chooses from approved components.
- Meta rewards distinct concepts, not small text changes ([04 §2](04-meta-ads-facebook-instagram.md)). Use templates to produce concepts faster, not to make ten near-copies.
- **Remotion license:** free, including commercially, for individuals and for-profit organizations with up to 3 employees; larger companies need a paid license. Terms change slightly in Remotion 5 ([license](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)).

## 6. reel0

**Purpose.** Finds the best moments in a long video and cuts them into short vertical clips.

**Main features**
- Transcribes speech with Deepgram, then uses AI to choose moments that match your criteria.
- Cuts several clips in parallel with FFmpeg.
- Exports 1080×1920 with burned-in captions and a hook title.
- Restarts failed steps through Vercel Workflow.

**Programming languages.** TypeScript.

**Installation.** Needs pnpm, plus Vercel Blob, Vercel Sandbox, Deepgram and AI Gateway credentials.

```bash
git clone https://github.com/vercel-labs/reel0.git
```

```bash
cd reel0 && pnpm install
```

Create `.env.local` with `BLOB_READ_WRITE_TOKEN`, `VERCEL_OIDC_TOKEN`, `DEEPGRAM_API_KEY` and `AI_GATEWAY_API_KEY`, then:

```bash
pnpm dev
```

**Commercial reuse**
- Turn one long creator review or product demo into several test ads. Get written usage rights from the creator first.
- It chooses from the transcript, so silent product footage will not work well.
- **Move the captions.** The code places them 120–350 px from the bottom, inside the 672 px that [03 §3](03-ai-video-creation.md#3-export-specs-and-safe-zones) says to keep clear for app buttons.
- Horizontal footage gets black bars instead of being cropped. Change the FFmpeg filter for a better result.
- I found no user login in the app. Add one before putting it online, or anyone could spend your credits.
- It is small (31 stars) and lightly maintained. Treat it as sample code you own.

## 7. eve-data-analyst-template

**Purpose.** Answers business questions in Slack from a Postgres database.

**Main features**
- Replies with the number, the period, and a chart or table; shows the SQL it used.
- Uses metric definitions you write in one Markdown file.
- Read-only by design: dedicated database user, read-only transactions, time limits, and approval for expensive queries.
- Different people can have different data access.

**Programming languages.** TypeScript and SQL.

**Installation.** Needs Node.js 24, pnpm, the Vercel CLI and Postgres 14+. Deploy with the README's button, clone your copy, then:

```bash
pnpm install && vercel link && vercel env pull .env.local
```

Add `DATABASE_URL` and `ANALYST_SEED_DEMO_DATA=true` to `.env.local`, then:

```bash
pnpm db:setup && pnpm dev
```

**Commercial reuse**
- Load Shopify orders, Meta and TikTok spend, supplier costs, refunds and chargebacks into Postgres. The template does not do this for you.
- Replace the software metrics (MRR, churn) with contribution margin, break-even ROAS, blended MER and refund rate.
- Then ask: "Which products lost money after ads last week?"
- Keep decisions to stop or scale an ad in fixed rules ([04 §4](04-meta-ads-facebook-instagram.md#4-kill-and-scale-decision-rules)), not in the chat answer.
- Load only the customer data you need; leave out names, emails and addresses.

## 8. workflow-builder-template

**Purpose.** A visual, drag-and-drop automation builder you can host and brand yourself, similar to Zapier.

**Main features**
- Triggers by webhook, schedule, manual start or database event.
- Built-in actions for AI text and images, fal.ai video, Firecrawl, Slack, Stripe, Resend, GitHub and more.
- Creates workflows from a plain-language description and exports them as TypeScript.
- Includes login, run history and logs. `pnpm create-plugin` adds new integrations.

**Programming languages.** TypeScript, with some SQL.

**Installation.** Needs Node.js (the repo pins version 22), pnpm and PostgreSQL.

```bash
git clone https://github.com/vercel-labs/workflow-builder-template.git
```

```bash
cd workflow-builder-template && pnpm install
```

Create `.env.local` with `DATABASE_URL`, `BETTER_AUTH_SECRET`, `BETTER_AUTH_URL` and `AI_GATEWAY_API_KEY`, then:

```bash
pnpm db:push && pnpm dev
```

**Commercial reuse**
- Run: new product → research → margin check → draft video → Slack approval → **paused** ad.
- You must write the Shopify, Meta, TikTok and CJ plugins. None is included.
- Could become a client-facing product, since Apache-2.0 allows resale. That needs customer data separation, billing and a security review first.
- **Update dependencies before any deployment.** It had the most known vulnerabilities of the templates I audited, and it uses a beta of the workflow engine.
- If you only need a few fixed automations, Shopify Flow or scheduled scripts are simpler.

## 9. emulate

**Purpose.** Runs realistic local copies of popular APIs, so you can test without real accounts, emails or charges.

**Main features**
- Covers Stripe, Resend, Slack, Google, GitHub, AWS and others; data persists between calls while it runs.
- Imitates OpenAI, Anthropic and Gemini with fixed replies, so agent tests cost nothing.
- Lets you write emulators for other APIs, such as a supplier.
- The source code adds the **Shopify Storefront API**: products, search, cart, discounts and a test checkout.

**Programming languages.** TypeScript.

**Installation**

```bash
npm install -D emulate
```

```bash
npx emulate start --service stripe,ai
```

**Commercial reuse**
- Test the pipeline automatically: failed payments, duplicate events, refused AI requests.
- Write a CJ emulator to test out-of-stock and price-change cases without placing orders.
- **Shopify support is not published yet.** npm has 0.15.0, which rejects `--service shopify`; it is listed for 0.16.0. Until that release, build from source or use a Shopify development store.
- It covers the Storefront API (shopper side), not the Admin API used to manage products and orders.

## 10. just-bash

**Purpose.** A simulated command line with its own in-memory files, so an agent can work on data without touching your server.

**Main features**
- Supports common commands including `grep`, `awk`, `jq` (JSON), `sqlite3` and `xan` (CSV).
- **No network access by default**; when enabled, only approved addresses work.
- Can attach credentials to requests without showing them to the agent.
- Optional Python and JavaScript, plus limits on runtime and loops.
- The companion [bash-tool](https://github.com/vercel-labs/bash-tool) (MIT) plugs it into Vercel's AI SDK.

**Programming languages.** TypeScript.

**Installation.** Needs Node.js 20.19+.

```bash
npm install just-bash
```

With the AI SDK tool:

```bash
npm install bash-tool just-bash
```

**Commercial reuse**
- Let an agent filter large supplier catalogs, ad exports and reviews without filling its context window.
- Compare product candidates with repeatable commands, not model arithmetic.
- It is **beta software and not a full virtual machine**. For code from strangers or customers, use a real isolated sandbox.

---

## Considered but not chosen

| Repository | Why not |
|---|---|
| [open-agents](https://github.com/vercel-labs/open-agents) (5,950 stars) | Now only a website pointing to `eve`, which lives in the separate `vercel` organization |
| [store-front-agent-example](https://github.com/vercel-labs/store-front-agent-example) | Very relevant shopping assistant, but **no license**: read it for ideas, do not copy the code |
| [agentic-commerce-skills](https://github.com/vercel-labs/agentic-commerce-skills) | Helps custom Next.js stores support the Universal Commerce Protocol; no license, unchanged since February 2026 |
| [durable-web-research-agent](https://github.com/vercel-labs/durable-web-research-agent) | Good cited-research pattern, but no license |
| [webreel](https://github.com/vercel-labs/webreel) | Records website demos; recording failed in my test, and store screen recordings are a niche ad format |
| [knowledge-agent-template](https://github.com/vercel-labs/knowledge-agent-template) | Useful for support answers, but installation failed in my test |
| [skills](https://github.com/vercel-labs/skills) and [agent-skills](https://github.com/vercel-labs/agent-skills) | Good for sharing agent skills; the collection covers web development, not commerce |
| [ai-python](https://github.com/vercel-labs/ai-python) | Solid beta Python agent library, but overlaps with the Claude Agent SDK chosen in [08 §3](08-ai-agent-architecture.md#3-multi-agent-pattern-and-framework-choice) |

## Using them commercially

**Licenses.** MIT and Apache-2.0 both allow commercial use, changes and resale. Keep the copyright and license text. Under Apache-2.0, also state which files you changed. Neither gives you rights to Vercel's names or logos. No license means no permission to reuse. This is not legal advice; have an attorney review before selling a product built on these.

**Vercel dependence.** `ai-cli` needs Vercel AI Gateway. `reel0` and the two `eve` templates are built around Vercel services. The other repositories can run elsewhere, though `workflow-builder-template` uses AI Gateway for its AI features.

**Stability.** Vercel Labs publishes experiments, and most of these are below version 1.0 or are templates. Pin exact versions, and keep your own copy of any template you use.

## Suggested order

1. **Build the profit check** with `mcp-handler`. It uses rules you already have and protects every later step.
2. **Add `agent-browser`** to product research, read-only and limited to approved sites.
3. **Make creatives for one product** with `ai-cli`. Compare cost and quality with HeyGen before choosing.
4. **Launch through the official Meta and TikTok MCP servers**: create ads paused, and have a person approve spending.
5. **After real orders arrive**, add the data analyst. Add `json-render` when making videos by hand becomes the bottleneck.
6. **Leave `workflow-builder-template` until last.** Automate only what already works by hand.

## Test results

Tested on 2026-12-26 on Linux with Node 22.24 and Python 3.13. No paid services, accounts or API keys were used, so **no video was generated and no template was run end to end**.

| Repository | Commit read | What I checked | Result |
|---|---|---|---|
| agent-browser | `e461e8e` | Installed 0.45.1, opened a page, listed its elements | Works |
| ai-cli | `fcdf85b` | Installed 0.9.2, read the video command options | Installs; generation not tested |
| mcp-handler | `42c523f` | Installed 2.6.0, called a sample margin tool | Works |
| marketing-team-eve-template | `808a765` | Install and type check | Pass (on Node 22; it asks for 24) |
| json-render | `6907fa9` | Installed 0.24.0, built a component catalog | Works; video not rendered |
| reel0 | `987ef01` | Install and type check | Pass |
| eve-data-analyst-template | `143e56b` | Install and type check | Pass (on Node 22; it asks for 24) |
| workflow-builder-template | `3ed5b14` | Install and type check | Pass after running `scripts/discover-plugins.ts` |
| emulate | `26cbc9b` | Installed 0.15.0, created a Stripe customer, tried Shopify | Stripe works; Shopify missing from npm |
| just-bash | `b6e39d4` | Installed 3.6.5, ran `jq`, tried the network | Works; network blocked as documented |

**Known vulnerabilities in pinned production dependencies** (`pnpm audit --prod`; counts advisories, not confirmed exploitable flaws):

| Template | Critical | High | Moderate |
|---|---|---|---|
| workflow-builder-template | 12 | 110 | 115 |
| reel0 | 5 | 72 | 67 |
| marketing-team-eve-template | 1 | 14 | 13 |
| eve-data-analyst-template | 2 | 10 | 10 |

## Method and sources

GitHub search returned 382 repositories in the organization. I screened them by name and description, cloned 30, and read the READMEs and key source files of the most relevant. Searches of the organization for "shopify" and "ads" returned nothing. Star counts and activity come from the GitHub API on the research date and will change. Features come from each repository's README unless listed under test results. Other sources: [eve deployment docs](https://eve.dev/docs/guides/deployment), [Remotion license](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md), and this project's `docs/`.
