#!/usr/bin/env python3
"""Structural validator for the flow plugin. Run from repo root: python3 scripts/validate.py"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Commands planned but not built yet: `flow:<name>` references to these are allowed.
PLANNED = {"design", "plan", "build", "ship", "interview", "survey", "scaffold",
           "roadmap", "fix", "glossary", "adr", "config"}
MAX_SPINE_LINES = 160
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")

failed = False


def report(title, problems):
    """Print one OK/FAIL line per check group, then the problems indented."""
    global failed
    if problems:
        failed = True
        print(f"FAIL  {title}")
        for p in problems:
            print(f"      - {p}")
    else:
        print(f"OK    {title}")


def rel(p):
    return p.relative_to(ROOT)


def frontmatter(path):
    """Minimal parser: top-level `key:` lines; indented lines continue the previous value.
    Returns a dict, or None if the file does not start with a --- block."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fm, key = {}, None
    for line in lines[1:]:
        if line.strip() == "---":
            return fm
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m and not line.startswith((" ", "\t")):
            key = m.group(1)
            fm[key] = m.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            fm[key] += " " + line.strip()
    return None  # never closed


def real_value(v):
    """A folded-block marker (>, |, >-) alone is not a value."""
    return bool(v) and v.strip(">|- ") != ""


def md_files(*dirs):
    out = []
    for d in dirs:
        out += sorted((ROOT / d).rglob("*.md"))
    return out


# ---- 1. manifests ----
probs = []
plugin = {}
try:
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    if plugin.get("name") != "flow":
        probs.append(f"plugin.json name is {plugin.get('name')!r}, expected 'flow'")
    if not SEMVER.match(str(plugin.get("version", ""))):
        probs.append(f"plugin.json version {plugin.get('version')!r} is not X.Y.Z")
    if not str(plugin.get("description", "")).strip():
        probs.append("plugin.json description is empty")
except (OSError, ValueError) as e:
    probs.append(f"plugin.json: {e}")
try:
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    mv = market["plugins"][0].get("version")
    if plugin and mv != plugin.get("version"):
        probs.append(f"marketplace version {mv!r} != plugin.json version {plugin.get('version')!r}")
except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
    probs.append(f"marketplace.json: {e!r}")
report("manifests (plugin.json, marketplace.json)", probs)

# ---- 2-4. skills ----
agent_names = {p.stem for p in (ROOT / "agents").glob("*.md")}
skill_dirs = [d for d in sorted((ROOT / "skills").iterdir())
              if d.is_dir() and d.name != "_shared"] if (ROOT / "skills").is_dir() else []
skill_names = {d.name for d in skill_dirs}
p_fm, p_size, p_hand = [], [], []
for d in skill_dirs:
    f = d / "SKILL.md"
    if not f.is_file():
        p_fm.append(f"{rel(d)}: SKILL.md missing")
        continue
    fm = frontmatter(f)
    if fm is None:
        p_fm.append(f"{rel(f)}: no valid --- frontmatter")
    else:
        if fm.get("name") != d.name:
            p_fm.append(f"{rel(f)}: name {fm.get('name')!r} != dir {d.name!r}")
        if not real_value(fm.get("description", "")):
            p_fm.append(f"{rel(f)}: description empty")
        for a in re.findall(r"[\w-]+", fm.get("agents", "")):
            if a not in agent_names:
                p_fm.append(f"{rel(f)}: agent {a!r} has no agents/{a}.md")
    text = f.read_text(encoding="utf-8")
    n = len(text.splitlines())
    if n > MAX_SPINE_LINES:
        p_size.append(f"{rel(f)}: {n} lines (max {MAX_SPINE_LINES})")
    if "_shared/artifacts.md" not in text:
        p_hand.append(f"{rel(f)}: does not mention _shared/artifacts.md")
report(f"skills frontmatter ({len(skill_dirs)} skills)", p_fm)
report(f"spine size (<= {MAX_SPINE_LINES} lines)", p_size)
report("handoff contract (_shared/artifacts.md)", p_hand)

# ---- 5. agents ----
probs = []
for f in sorted((ROOT / "agents").glob("*.md")):
    fm = frontmatter(f)
    if fm is None:
        probs.append(f"{rel(f)}: no valid --- frontmatter")
        continue
    if fm.get("name") != f.stem:
        probs.append(f"{rel(f)}: name {fm.get('name')!r} != file stem {f.stem!r}")
    for k in ("description", "model", "tools"):
        if not real_value(fm.get(k, "")):
            probs.append(f"{rel(f)}: {k} missing or empty")
report(f"agents frontmatter ({len(agent_names)} agents)", probs)

# ---- 6-8. links, orphans, namespace refs ----
docs = md_files("skills", "agents")
link_re = re.compile(r"\]\(([^)\s]+)\)")
probs, linked = [], set()
for f in docs + ([ROOT / "README.md"] if (ROOT / "README.md").is_file() else []):
    if "templates" in f.parts:  # links in templates resolve in the rendered artifact, not here
        continue
    in_fence = False
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for target in link_re.findall(line):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (f.parent / target.split("#")[0]).resolve()
            if resolved.exists():
                linked.add((f, resolved))
            else:
                probs.append(f"{rel(f)}:{i}: broken link {target}")
report("relative links", probs)

shared = sorted((ROOT / "skills/_shared").glob("*")) if (ROOT / "skills/_shared").is_dir() else []
probs = [f"{rel(s)}: not linked from any other skills/ or agents/ .md"
         for s in shared
         if not any(t == s.resolve() and src.resolve() != s.resolve() and src in docs
                    for src, t in linked)]
report(f"no orphans in skills/_shared ({len(shared)} files)", probs)

ns_re = re.compile(r"flow:([a-z][a-z0-9-]*)")
known = skill_names | agent_names | PLANNED
probs = []
for f in docs:
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        for name in ns_re.findall(line):
            if name not in known:
                probs.append(f"{rel(f)}:{i}: unknown flow:{name}")
report("namespace references (flow:<name>)", probs)

print("\nFAILED" if failed else "\nALL OK")
sys.exit(1 if failed else 0)
