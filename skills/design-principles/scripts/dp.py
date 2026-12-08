#!/usr/bin/env python3
"""Scaffold and validate a project's .design-principles/ directory. Standard library only.

Usage:
  dp.py init  [--dir PROJECT_ROOT]            create .design-principles/ from templates (never overwrites;
                                              creates PROJECT_ROOT if missing; --dir is always the project root)
  dp.py check [--dir PROJECT_ROOT] [--strict] validate overrides.md; warn on TODO left in profile.md / tokens.md
                                              (--strict turns TODO warnings and proposed entries into errors)
"""
import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL / "templates" / "project"
REFERENCES = SKILL / "references"
DIRNAME = ".design-principles"

REQUIRED = ["Status", "Type", "Plugin rule", "Decision", "Reason", "Scope", "Decided by", "Date"]
STATUS = re.compile(r"^(proposed|active|expired|retired|superseded by DP-\d{3,})$")
TYPES = {"override", "extension"}
HEADING = re.compile(r"^## (DP-\d{3,}) · (.+)$")
FIELD = re.compile(r"^- ([A-Za-z ]+): ?(.*)$")


def project_root(path: Path) -> Path:
    """Accept the project root or the .design-principles directory itself."""
    return path.parent if path.name == DIRNAME else path


def init(root: Path) -> int:
    root.mkdir(parents=True, exist_ok=True)
    target = root / DIRNAME
    target.mkdir(exist_ok=True)
    created, skipped = [], []
    for src in sorted(TEMPLATES.iterdir()):
        dst = target / src.name
        if dst.exists():
            skipped.append(src.name)
            continue
        shutil.copyfile(src, dst)
        created.append(src.name)
    for name in created:
        print(f"created  {DIRNAME}/{name}")
    for name in skipped:
        print(f"kept     {DIRNAME}/{name} (already exists)")
    print("next: fill every TODO in profile.md and tokens.md")
    return 0


def known_rule_ids() -> set:
    """Rule ids defined in the plugin references (`**[XXX-n]**`) plus CORE-1..12."""
    ids = {f"CORE-{n}" for n in range(1, 13)}
    for f in REFERENCES.glob("*.md"):
        ids.update(re.findall(r"\*\*\[([A-Z]{2,5}-\d+)\]\*\*", f.read_text(encoding="utf-8")))
    return ids


def parse(text: str):
    entries, current, fenced = [], None, False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        m = HEADING.match(line)
        if m:
            current = {"id": m.group(1), "title": m.group(2), "fields": {}}
            entries.append(current)
            continue
        if current is not None:
            f = FIELD.match(line)
            if f:
                current["fields"][f.group(1).strip()] = f.group(2).strip()
    return entries


def check(root: Path, strict: bool = False) -> int:
    path = root / DIRNAME / "overrides.md"
    if not path.exists():
        print(f"error: {path} not found (run: dp.py init)")
        return 1
    entries = parse(path.read_text(encoding="utf-8"))
    errors, warnings = [], []
    known_rules = known_rule_ids()
    for name in ("profile.md", "tokens.md"):
        doc = root / DIRNAME / name
        if doc.exists():
            n = len(re.findall(r"\bTODO\b", doc.read_text(encoding="utf-8")))
            if n:
                warnings.append(f"{name}: {n} TODO left to fill in")
    ids = [e["id"] for e in entries]
    for dup in {i for i in ids if ids.count(i) > 1}:
        errors.append(f"{dup}: duplicate id")
    known = set(ids)
    today = date.today()
    for e in entries:
        i, f = e["id"], e["fields"]
        for key in REQUIRED:
            if not f.get(key):
                errors.append(f"{i}: missing field '{key}'")
        status = f.get("Status", "")
        if status and not STATUS.match(status):
            errors.append(f"{i}: invalid Status '{status}'")
        sup = re.match(r"superseded by (DP-\d{3,})", status)
        if sup and sup.group(1) not in known:
            errors.append(f"{i}: superseded by unknown {sup.group(1)}")
        if sup and sup.group(1) == i:
            errors.append(f"{i}: superseded by itself")
        if f.get("Type") and f["Type"] not in TYPES:
            errors.append(f"{i}: invalid Type '{f['Type']}'")
        rule = f.get("Plugin rule", "")
        if f.get("Type") == "override" and rule.lower() == "none":
            errors.append(f"{i}: an override must name the plugin rule it deviates from")
        for rid in re.findall(r"\b[A-Z]{2,5}-\d+\b", rule):
            if rid not in known_rules:
                errors.append(f"{i}: unknown plugin rule id {rid}")
        if status == "proposed":
            (errors if strict else warnings).append(f"{i}: proposed, needs a person to confirm or remove")
        d = f.get("Date", "")
        if d and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            errors.append(f"{i}: Date must be YYYY-MM-DD")
        rev = f.get("Review", "")
        if status == "active" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", rev):
            try:
                if date.fromisoformat(rev) < today:
                    warnings.append(f"{i}: review date {rev} has passed")
            except ValueError:
                errors.append(f"{i}: invalid Review date '{rev}'")
        if status == "active" and f.get("Scope", "").lower() == "global" and f.get("Type") == "override":
            warnings.append(f"{i}: global override; prefer a narrower scope if possible")
    if strict:
        errors.extend(w for w in warnings if "TODO" in w)
        warnings = [w for w in warnings if "TODO" not in w]
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    if errors:
        print(f"dp check: FAILED ({len(errors)} errors, {len(warnings)} warnings)")
        return 1
    print(f"dp check: OK ({len(entries)} entries, {len(warnings)} warnings)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["init", "check"])
    ap.add_argument("--dir", default=".", help="project root (default: current directory)")
    ap.add_argument("--strict", action="store_true", help="TODO and proposed entries become errors")
    args = ap.parse_args()
    root = project_root(Path(args.dir).resolve())
    return init(root) if args.command == "init" else check(root, args.strict)


if __name__ == "__main__":
    sys.exit(main())
