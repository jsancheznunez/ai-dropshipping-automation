---
name: ai-guardrails-security
description: "Design spend caps, approval gates, kill switch, prompt-injection containment, secrets handling and audit logs for AI agents that touch money or publish content. Use whenever an agent gets write access."
---

# AI safety, security and guardrails

Use this skill to keep agents safe (source: `docs/08-ai-agent-architecture.md` §4, §6).

## Gate design [heuristic]
| Action class | Default | Gate |
|---|---|---|
| Reads, research, reporting | Allow | — |
| Create paused campaign/creative; draft listing | Allow | Evaluator policy check logged |
| Activate ads, budget/bid changes | **Deny → approval** | Request: amount, product, break-even rationale, rule triggered, rollback; reject if today's spend + request > cap |
| Supplier order without payment | Allow | — |
| Supplier payment, any purchase | **Deny → approval** | Daily supplier cap; matched to paid orders |
| Bulk price/status changes, theme publish, refunds beyond policy | **Deny → approval** | Show count and list first |
| Social publishing | **Deny → approval** | AI disclosure verified |
| Pause campaign / kill switch | Allow | Always permitted |

## Kill switch
One flag read by every hook; when tripped, deny all writes and pause active campaigns. Trip on: daily spend > cap, chargeback ratio >0.5%, reserve/hold notice, ad account restriction, ledger mismatch.

## Prompt injection
"No browser agent is immune" (Anthropic). Agents that read scraped content get **no write tools**; their outputs are schema-validated fields, never instructions.

## Secrets and audit
Keep secrets out of committed settings (Claude Code "don't ask again" entries have leaked secrets); hook code is privileged; log every approval and write; reconcile with platform activity logs.

## Lessons
Project Vend: an AI "CEO" approved lenient requests ~8× as often as it denied them; agents needed cost visibility, procedures and no direct payment access. Approvals cannot be delegated to another agent.

## Output
Guardrail spec: gates per tool, caps, kill-switch triggers, logging, and test cases.

---
Skill T8 in `docs/expert-roster.md`. Lead: `ai-governance-advisor`. Used by: `ai-governance-advisor`, `ai-agent-architect`, `integrations-engineer`, `payments-risk-advisor`.
