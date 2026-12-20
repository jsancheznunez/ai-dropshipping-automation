---
name: multi-agent-design
description: "Design AI agent teams with the orchestrator–worker pattern, Claude Agent SDK, scoped tools, shared state and evaluation. Use when architecting, extending or reviewing the agent team."
---

# Multi-agent system design

Use this skill to design the agent system (source: `docs/08-ai-agent-architecture.md` §1, §3).

## Pattern
- **Orchestrator–worker:** one lead agent plans, delegates to specialist subagents, and writes its plan to external memory. Anthropic's multi-agent research system used ~15× the tokens of a chat, so reserve it for work that needs it.
- Specialists get narrow prompts, scoped tools and schema-valid outputs; they exchange records via shared tables, not free text.
- A separate evaluator (differently prompted, ideally a different model) reviews claims and creatives before publishing.

## Claude Agent SDK / Claude Code
- Permission order: hooks → deny rules → ask rules → mode → allow rules → `canUseTool` callback (use it for spend approvals).
- Project subagents live in `.claude/agents/*.md` (frontmatter: `name`, `description`, `tools`, `skills`, `model`…); skills in `.claude/skills/<name>/SKILL.md`. Listing skills in `skills:` preloads their full content.
- A subagent can spawn subagents only if it has the `Agent` tool, within the depth limit.
- Known issue (SDK #438): with streaming input and background subagents, PreToolUse hooks were skipped — pin versions and test hooks.

## Scheduling [heuristic]
Event-driven order/tracking sync; daily performance and ledger; ad decisions every 2–3 days; weekly discovery and creative batches; monthly tariff/policy refresh. Use cron-triggered runs and a task queue, not free-running loops.

## Output
Architecture: roles, tools per role, data flow, gates, schedule, and evaluation plan.

---
Skill T7 in `docs/expert-roster.md`. Lead: `ai-agent-architect`. Used by: `ai-agent-architect`, `integrations-engineer`, `ai-governance-advisor`, `engagement-manager`.
