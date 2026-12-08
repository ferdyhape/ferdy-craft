#!/usr/bin/env python3
"""Consistency checks for the ferdy-craft plugin. Standard library only."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        err(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
        return {}


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(f"{path.relative_to(ROOT)}: missing frontmatter")
        return {}
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields


# manifests
plugin = load_json(ROOT / ".claude-plugin" / "plugin.json")
market = load_json(ROOT / ".claude-plugin" / "marketplace.json")
version = plugin.get("version", "")
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    err(f"plugin.json: version {version!r} is not SemVer")
if plugin.get("name") != "ferdy-craft":
    err("plugin.json: name must be 'ferdy-craft'")
entries = market.get("plugins", [])
if not any(p.get("name") == plugin.get("name") for p in entries):
    err("marketplace.json: no entry matching plugin.json name")

# skills
skills_dir = ROOT / "skills"
skill_names = []
for d in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
    skill_names.append(d.name)
    skill_md = d / "SKILL.md"
    if not skill_md.exists():
        err(f"skills/{d.name}: missing SKILL.md")
        continue
    fm = frontmatter(skill_md)
    if fm.get("name") != d.name:
        err(f"skills/{d.name}/SKILL.md: frontmatter name {fm.get('name')!r} != directory name")
    if len(fm.get("description", "")) < 40:
        err(f"skills/{d.name}/SKILL.md: description missing or too short")
    # relative links must resolve
    for target in re.findall(r"\]\((references/[^)#]+)", skill_md.read_text(encoding="utf-8")):
        if not (d / target).exists():
            err(f"skills/{d.name}/SKILL.md: broken link {target}")

# project template scaffolds and validates (dp.py)
import subprocess
import tempfile

dp = ROOT / "skills" / "design-principles" / "scripts" / "dp.py"
if dp.exists():
    with tempfile.TemporaryDirectory() as tmp:
        for cmd in ("init", "check"):
            r = subprocess.run([sys.executable, str(dp), cmd, "--dir", tmp], capture_output=True, text=True)
            if r.returncode != 0:
                err(f"dp.py {cmd} failed: {(r.stdout + r.stderr).strip()[:200]}")

# stable rule ids: unique definitions, no dangling references
for sk in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
    docs = [sk / "SKILL.md"] + sorted((sk / "references").glob("*.md"))
    defined: dict = {}
    for f in docs:
        for rid in re.findall(r"\*\*\[([A-Z]{2,5}-\d+)\]\*\*", f.read_text(encoding="utf-8")):
            if rid in defined:
                err(f"{f.relative_to(ROOT)}: rule id {rid} already defined in {defined[rid]}")
            defined[rid] = f.relative_to(ROOT)
    if not defined:
        continue
    for f in docs:
        for rid in set(re.findall(r"\[([A-Z]{2,5}-\d+)\]", f.read_text(encoding="utf-8"))):
            if rid not in defined and f.name != "decision-log.md":
                err(f"{f.relative_to(ROOT)}: reference to undefined rule id {rid}")

# README lists every skill
readme = (ROOT / "README.md").read_text(encoding="utf-8")
for name in skill_names:
    if f"skills/{name}/SKILL.md" not in readme:
        err(f"README.md: skill {name!r} not listed")

# CHANGELOG has a section for the current version and an Unreleased section
changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
if "## [Unreleased]" not in changelog:
    err("CHANGELOG.md: missing [Unreleased] section")
if version and f"## [{version}]" not in changelog and f"## [Unreleased]" not in changelog:
    err(f"CHANGELOG.md: no section for version {version}")

# ADR index lists every ADR file
adr_dir = ROOT / "docs" / "decisions"
index = (adr_dir / "README.md").read_text(encoding="utf-8")
for f in sorted(adr_dir.glob("[0-9][0-9][0-9][0-9]-*.md")):
    if f.name not in index:
        err(f"docs/decisions/README.md: {f.name} not in index")

# English-only guard: flag common Indonesian words in committed docs
indo = re.compile(r"\b(yang|dengan|untuk|tidak|adalah|jangan|halaman)\b", re.I)
for f in ROOT.rglob("*.md"):
    if ".git" in f.parts:
        continue
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        # trigger phrases in a frontmatter description may be Indonesian on purpose
        if line.startswith("description:"):
            continue
        if indo.search(line):
            err(f"{f.relative_to(ROOT)}:{i}: possible non-English text")
            break

if errors:
    print("validate: FAILED")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print(f"validate: OK (version {version}, skills: {', '.join(skill_names)})")
