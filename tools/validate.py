#!/usr/bin/env python3
"""Validate the skills pack.

Checks, for every skills/<name>/SKILL.md:
  - the file exists and starts with a YAML frontmatter block
  - frontmatter has non-empty name, description and when-to-use
  - frontmatter name equals the folder name
  - names are unique
  - the body has real content and stays under the line budget

Exit code 0 when everything passes, 1 otherwise.

Usage:
    python3 tools/validate.py [--max-lines 150] [root]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_KEYS = ("name", "description", "when-to-use")
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str, list[str]]:
    """Return (frontmatter, body, errors)."""
    errors: list[str] = []
    if not text.startswith("---"):
        return {}, text, ["missing frontmatter: file must start with '---'"]
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text, ["unterminated frontmatter: no closing '---'"]
    raw, body = parts[1], parts[2]
    data: dict[str, str] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            errors.append(f"frontmatter line is not 'key: value': {line!r}")
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip("\"'")
    return data, body.strip(), errors


def check_skill(path: Path, max_lines: int) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    fm, body, fm_errors = parse_frontmatter(text)
    errors.extend(fm_errors)

    for key in REQUIRED_KEYS:
        if not fm.get(key):
            errors.append(f"frontmatter is missing a value for {key!r}")

    name = fm.get("name", "")
    folder = path.parent.name
    if name and name != folder:
        errors.append(f"frontmatter name {name!r} does not match folder {folder!r}")
    if name and not KEBAB.match(name):
        errors.append(f"name {name!r} is not kebab-case")

    if len(body.splitlines()) < 8:
        errors.append("body is too short to be a useful skill (under 8 lines)")

    total = len(text.splitlines())
    if total > max_lines:
        errors.append(f"file is {total} lines, over the {max_lines}-line budget")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a skills pack.")
    parser.add_argument("root", nargs="?", default=".", help="pack root (default: .)")
    parser.add_argument("--max-lines", type=int, default=150)
    args = parser.parse_args(argv)

    root = Path(args.root)
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        print(f"error: no skills/ directory under {root}", file=sys.stderr)
        return 1

    files = sorted(skills_dir.glob("*/SKILL.md"))
    if not files:
        print(f"error: no SKILL.md files under {skills_dir}", file=sys.stderr)
        return 1

    seen: dict[str, Path] = {}
    failures = 0
    for path in files:
        problems = check_skill(path, args.max_lines)
        text = path.read_text(encoding="utf-8")
        fm, _, _ = parse_frontmatter(text)
        name = fm.get("name", "")
        if name:
            if name in seen:
                problems.append(f"duplicate skill name {name!r} (also in {seen[name]})")
            else:
                seen[name] = path
        if problems:
            failures += 1
            print(f"FAIL {path}")
            for problem in problems:
                print(f"     - {problem}")
        else:
            print(f"ok   {path}  ({len(text.splitlines())} lines)")

    print()
    print(f"{len(files) - failures}/{len(files)} skills valid")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
