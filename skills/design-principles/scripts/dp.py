#!/usr/bin/env python3
"""Scaffold and validate a project's .design-principles/ directory. Standard library only.

Usage:
  dp.py init  [--dir PROJECT_ROOT]   create .design-principles/ from templates (never overwrites)
  dp.py check [--dir PROJECT_ROOT]   validate .design-principles/overrides.md
"""
import argparse
import re
import shutil
import sys
from datetime import date
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates" / "project"
DIRNAME = ".design-principles"

REQUIRED = ["Status", "Type", "Plugin rule", "Decision", "Reason", "Scope", "Decided by", "Date"]
STATUS = re.compile(r"^(proposed|active|expired|retired|superseded by DP-\d{3,})$")
TYPES = {"override", "extension"}
HEADING = re.compile(r"^## (DP-\d{3,}) · (.+)$")
FIELD = re.compile(r"^- ([A-Za-z ]+): ?(.*)$")


def init(root: Path) -> int:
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


def parse(text: str):
    entries, current = [], None
    for line in text.splitlines():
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


def check(root: Path) -> int:
    path = root / DIRNAME / "overrides.md"
    if not path.exists():
        print(f"error: {path} not found (run: dp.py init)")
        return 1
    entries = parse(path.read_text(encoding="utf-8"))
    errors, warnings = [], []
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
        if f.get("Type") == "override" and f.get("Plugin rule", "").lower() == "none":
            errors.append(f"{i}: an override must name the plugin rule it deviates from")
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
    args = ap.parse_args()
    root = Path(args.dir).resolve()
    return init(root) if args.command == "init" else check(root)


if __name__ == "__main__":
    sys.exit(main())
