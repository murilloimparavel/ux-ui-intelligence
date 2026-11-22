#!/usr/bin/env python3
"""Validate the cross-agent skill bundle using only the Python standard library."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "ux-ui-intelligence"
SKILL_FILE = SKILL_DIR / "SKILL.md"
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCE_PATTERN = re.compile(r"^\s*(```|~~~)", re.MULTILINE)
PLACEHOLDER_PATTERN = re.compile(r"\b(TODO|TBD|FIXME|PLACEHOLDER)\b", re.IGNORECASE)


def validate() -> list[str]:
    errors: list[str] = []
    required_files = [
        ROOT / "README.md",
        ROOT / "LICENSE",
        ROOT / "SOURCES.md",
        ROOT / "evals" / "activation-and-quality.md",
        SKILL_FILE,
    ]
    for path in required_files:
        if not path.is_file():
            errors.append(f"Missing required file: {path.relative_to(ROOT)}")

    if not SKILL_FILE.is_file():
        return errors

    content = SKILL_FILE.read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if frontmatter is None:
        errors.append("SKILL.md must start with a YAML frontmatter block")
        return errors

    fields = frontmatter.group(1)
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fields, re.MULTILINE)
    description_match = re.search(r"^description:\s*(.+?)\s*$", fields, re.MULTILINE)
    if name_match is None:
        errors.append("Frontmatter must contain a lowercase hyphenated name")
    elif name_match.group(1) != SKILL_DIR.name:
        errors.append("Frontmatter name must match the skill directory name")
    if description_match is None or len(description_match.group(1)) < 20:
        errors.append("Frontmatter must contain a useful description")

    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        fences = FENCE_PATTERN.findall(text)
        if len(fences) % 2:
            errors.append(f"Unbalanced code fence: {path.relative_to(ROOT)}")
        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).strip()
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            local_path = target.split("#", 1)[0]
            if not local_path:
                continue
            resolved = (path.parent / local_path).resolve()
            if not resolved.is_file():
                errors.append(
                    f"Broken local link in {path.relative_to(ROOT)}: {target}"
                )
        if path != ROOT / "evals" / "activation-and-quality.md" and PLACEHOLDER_PATTERN.search(text):
            errors.append(f"Unfinished placeholder found: {path.relative_to(ROOT)}")

    if not list((SKILL_DIR / "references").glob("*.md")):
        errors.append("The skill should contain at least one routed reference")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"Validation failed with {len(errors)} issue(s).")
        return 1
    print("Skill bundle structure, links, and frontmatter are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
