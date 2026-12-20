---
name: agent-authoring
description: "Create or improve a Claude Code project subagent in .claude/agents/ for the expert team, with correct frontmatter, scoped tools and preloaded skills. Use when adding a new expert or changing an existing agent."
---

# Agent authoring

Use this skill to add or improve an agent on the team. Everything lives in this project.

## File format
`.claude/agents/<name>.md` — YAML frontmatter on line 1, then the system prompt in Markdown.
```markdown
---
name: kebab-case-name            # required; unique; matches the filename
description: "<Role> (<CODE>) on the dropshipping expert panel. <one-line job>. Use for <triggers>."
tools: Read, Grep, Glob, WebSearch, WebFetch   # advisors are read-only
skills:                          # preloaded in full at startup (max 32)
  - unit-economics
color: green
---
```
Supported fields: name, description, tools, disallowedTools, model, permissionMode, maxTurns, skills, mcpServers, hooks, memory, background, effort, isolation, color, initialPrompt. Unknown fields are silently ignored, so spell them exactly (camelCase).

## Team conventions
- **Advisors are read-only:** tools `Read, Grep, Glob, WebSearch, WebFetch`. Never give an advisor `Agent`, `Write`, `Edit` or `Bash`. Only `orchestrator` has `Agent`; only `meta-agent` writes files.
- **Description** starts with the role and code, gives the one-line job, and ends with "Use for …" triggers. Keep it under ~350 characters (all descriptions share a 15,000-token budget).
- **Body** follows the existing pattern: role and job · questions it answers · preloaded skills (with which it leads) · docs to read · how you work (read docs first, label sourced/heuristic/assumption, date facts, stay in lane) · answer format · boundaries (advise only; owner decides money, accounts, publishing, legal).
- **Skills:** list every skill the expert uses. Each skill has exactly one lead expert. Skills with `disable-model-invocation: true` cannot be preloaded.

## Adding a new expert — checklist
1. Check the roster first (`docs/expert-roster.md`); extend an existing expert if the job overlaps.
2. Pick a code (2–4 capitals) and kebab-case name.
3. Reuse existing skills; create new ones with `skill-authoring` only for genuinely new know-how.
4. Write the agent file.
5. Update `docs/expert-roster.md` (roster table, skills tables, matrix, per-agent skills and implementation mapping), the routing table and roster in `.claude/skills/expert-routing/SKILL.md`, the `Agent(...)` list in `.claude/agents/orchestrator.md`, and the team list in `CLAUDE.md`.
6. Run the validator and fix every error:
   ```bash
   python3 .claude/skills/agent-authoring/scripts/validate_team.py
   ```

## Improving an agent
Read the agent and its skills, find the gap (wrong facts, missing procedure, vague output, overlapping scope), make the smallest change that fixes it, keep facts tied to `docs/`, then run the validator. Record what changed and why in your reply.
