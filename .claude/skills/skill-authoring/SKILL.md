---
name: skill-authoring
description: "Create or improve a Claude Code project skill in .claude/skills/<name>/SKILL.md for the expert team, grounded in the docs research and wired to the agents that use it. Use when adding or editing a skill."
---

# Skill authoring

Use this skill to add or improve a skill. Skills hold the reusable know-how (rules, thresholds, procedures); agents preload them.

## File format
`.claude/skills/<name>/SKILL.md`; the folder name equals `name`. Frontmatter on line 1:
```markdown
---
name: kebab-case-name
description: "What it does. Use when <trigger>."   # ≤1,536 characters incl. when_to_use; aim for 1–2 sentences
---
```
Useful optional fields: `when_to_use`, `allowed-tools`, `user-invocable` (false hides it from the / menu), `disable-model-invocation` (true stops auto-loading **and** preloading into agents — don't use it for team skills), `context: fork` + `agent:`, `paths`. Supporting files (references, scripts) sit next to SKILL.md and are referenced from it. Keep SKILL.md under 500 lines; team skills aim for 40–90 lines because they are preloaded into every agent that lists them.

## Team conventions
Body structure: `# Title` · one-line purpose with its source docs section · key rules/thresholds (tables welcome) · procedure (numbered) · output format · footer line `Skill <ID> in docs/expert-roster.md. Lead: <agent>. Used by: <agents>.`
- Every number comes from `docs/` (cite the file and section) or is labeled **[heuristic]** / **[assumption]**. Date fast-moving facts.
- One canonical home per fact: tariffs, payments and unit economics → `docs/07…`; kill/scale rules → `docs/04…` §4; AI disclosure → `docs/03…` §5. Skills summarize and point there; update the doc first when facts change.
- IDs: Business B*, Legal & compliance L*, Marketing & creative M*, Technical T*, Operational O*.

## Wiring
1. Add the skill name to the `skills:` list of every agent that uses it.
2. Update `docs/expert-roster.md`: skills-by-category table, the "which agents use each skill" table, per-agent skill sets and the implementation mapping.
3. Run the validator:
   ```bash
   python3 .claude/skills/agent-authoring/scripts/validate_team.py
   ```
