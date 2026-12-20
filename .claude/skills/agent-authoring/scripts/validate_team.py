#!/usr/bin/env python3
"""Validate the expert team: agents in .claude/agents, skills in .claude/skills, and their wiring.

Usage: python3 .claude/skills/agent-authoring/scripts/validate_team.py [project_root]
Exits 1 on errors. Standard library only.
"""
import os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
AGENTS = os.path.join(ROOT, ".claude", "agents")
SKILLS = os.path.join(ROOT, ".claude", "skills")
AGENT_FIELDS = {"name", "description", "tools", "disallowedTools", "model", "permissionMode", "maxTurns",
                "autoCompactWindow", "skills", "mcpServers", "hooks", "memory", "background", "omitClaudeMd",
                "effort", "isolation", "color", "initialPrompt", "experimental"}
SKILL_FIELDS = {"name", "description", "when_to_use", "argument-hint", "arguments", "disable-model-invocation",
                "user-invocable", "allowed-tools", "disallowed-tools", "model", "effort", "context", "agent",
                "background", "hooks", "paths", "shell", "metadata", "license", "compatibility"}
COLORS = {"red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors, warnings = [], []

def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        errors.append(f"{path}: frontmatter must start on line 1"); return {}, text
    end = text.find("\n---", 4)
    if end < 0:
        errors.append(f"{path}: unterminated frontmatter"); return {}, text
    data, key = {}, None
    for line in text[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            val = re.sub(r"\s+#.*$", "", val) if not val.startswith('"') else val
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1].replace('\\"', '"')
            data[key] = val if val else []
        elif re.match(r"^\s+-\s+", line) and key is not None:
            if not isinstance(data[key], list): data[key] = []
            data[key].append(re.sub(r"^\s+-\s+", "", line).strip())
    return data, text[end + 4:]

skills = {}
for d in sorted(os.listdir(SKILLS)) if os.path.isdir(SKILLS) else []:
    p = os.path.join(SKILLS, d, "SKILL.md")
    if not os.path.isfile(p):
        if os.path.isdir(os.path.join(SKILLS, d)): errors.append(f"{d}: missing SKILL.md")
        continue
    fm, body = frontmatter(p)
    skills[d] = fm
    for k in fm:
        if k not in SKILL_FIELDS: warnings.append(f"skill {d}: unknown field '{k}'")
    if fm.get("name") != d: errors.append(f"skill {d}: name '{fm.get('name')}' must equal folder name")
    if not NAME_RE.match(d): errors.append(f"skill {d}: use lowercase letters, digits and hyphens")
    desc = fm.get("description") or ""
    if not desc: errors.append(f"skill {d}: missing description")
    if len(desc) + len(fm.get("when_to_use") or "") > 1536: errors.append(f"skill {d}: description over 1,536 chars")
    n = open(p, encoding="utf-8").read().count("\n")
    if n > 500: errors.append(f"skill {d}: SKILL.md has {n} lines (keep under 500)")

agents, used = {}, set()
for f in sorted(os.listdir(AGENTS)) if os.path.isdir(AGENTS) else []:
    if not f.endswith(".md"): continue
    p = os.path.join(AGENTS, f)
    fm, body = frontmatter(p)
    name = fm.get("name")
    agents[name] = fm
    for k in fm:
        if k not in AGENT_FIELDS: warnings.append(f"agent {f}: unknown field '{k}' (silently ignored by Claude Code)")
    if not name: errors.append(f"agent {f}: missing name"); continue
    if name + ".md" != f: errors.append(f"agent {f}: name '{name}' should match the filename")
    if not NAME_RE.match(name): errors.append(f"agent {f}: use lowercase letters, digits and hyphens")
    if not fm.get("description"): errors.append(f"agent {f}: missing description")
    if len(fm.get("description") or "") > 600: warnings.append(f"agent {f}: description over 600 chars")
    if fm.get("color") and fm["color"] not in COLORS: errors.append(f"agent {f}: invalid color '{fm['color']}'")
    sk = fm.get("skills") or []
    if isinstance(sk, str): sk = [s.strip() for s in sk.split(",") if s.strip()]
    if len(sk) > 32: errors.append(f"agent {f}: more than 32 preloaded skills")
    for s in sk:
        used.add(s)
        if s not in skills: errors.append(f"agent {f}: skill '{s}' not found in .claude/skills")
        elif str(skills[s].get("disable-model-invocation", "")).lower() in ("true", "yes", "on", "1"):
            errors.append(f"agent {f}: skill '{s}' has disable-model-invocation and cannot be preloaded")
    tools = fm.get("tools") or ""
    if isinstance(tools, list): tools = ", ".join(tools)
    if len(body.strip()) < 200: warnings.append(f"agent {f}: very short system prompt")
    if name not in ("orchestrator", "meta-agent"):
        for t in ("Agent", "Write", "Edit", "Bash"):
            if re.search(rf"(^|[,\s]){t}([,(\s]|$)", tools):
                errors.append(f"agent {f}: advisors must be read-only but has '{t}'")

for s in skills:
    if s not in used: warnings.append(f"skill {s}: not preloaded by any agent")

orch = agents.get("orchestrator")
if orch:
    tools = orch.get("tools") or ""
    if isinstance(tools, list): tools = ", ".join(tools)
    m = re.search(r"Agent\(([^)]*)\)", tools)
    listed = {x.strip() for x in m.group(1).split(",")} if m else set()
    experts = {a for a in agents if a not in ("orchestrator", "meta-agent")}
    for a in sorted(experts - listed): errors.append(f"orchestrator: expert '{a}' missing from Agent(...) list")
    for a in sorted(listed - set(agents)): errors.append(f"orchestrator: Agent(...) lists unknown agent '{a}'")
else:
    errors.append("orchestrator agent missing")
if "meta-agent" not in agents: errors.append("meta-agent missing")

roster = os.path.join(ROOT, "docs", "expert-roster.md")
if os.path.isfile(roster):
    rt = open(roster, encoding="utf-8").read()
    for a in agents:
        if f"`{a}`" not in rt and a not in ("orchestrator", "meta-agent"):
            warnings.append(f"docs/expert-roster.md does not mention agent `{a}`")
    for s in skills:
        if f"`{s}`" not in rt: warnings.append(f"docs/expert-roster.md does not mention skill `{s}`")
claude_md = os.path.join(ROOT, "CLAUDE.md")
if os.path.isfile(claude_md):
    ct = open(claude_md, encoding="utf-8").read()
    for a in agents:
        if f"`{a}`" not in ct: warnings.append(f"CLAUDE.md does not mention agent `{a}`")

print(f"{len(agents)} agents, {len(skills)} skills")
for w in warnings: print("WARN ", w)
for e in errors: print("ERROR", e)
print("OK" if not errors else f"{len(errors)} error(s)")
sys.exit(1 if errors else 0)
