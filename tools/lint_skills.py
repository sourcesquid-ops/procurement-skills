#!/usr/bin/env python
"""Validate every skill package in this repository.

    python tools/lint_skills.py [--root .] [--strict]

Checks, per archive:
  * SKILL.md exists at the archive root and parses as frontmatter + body
  * `name` is a valid slug and equals the archive slug (skill-NN-<name>.zip)
  * `description` is present and at most 1024 characters
  * `license` is declared
  * every `references/...` pointer resolves to a file inside the archive
  * SKILL.md stays within 500 lines (warning above 400)
  * no bash-only `cat .sourcesquid/context.md` portability blocker
  * volatile-data skills carry a data-currency notice, legal ones a disclaimer

Exit code: 0 clean, 1 errors, 1 on warnings with --strict.
"""
from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REF_POINTER = re.compile(r"references/[A-Za-z0-9._-]+\.md")
MAX_LINES = 500
WARN_LINES = 400


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    out: dict[str, str] = {}
    for line in text[3:end].splitlines():
        if not line.strip() or line.startswith(" "):
            continue
        if ":" in line:
            key, value = line.split(":", 1)
            out[key.strip()] = value.strip().strip('"')
    return out


def check_archive(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    slug = path.stem.split("-", 2)[2] if path.stem.count("-") >= 2 else path.stem

    with zipfile.ZipFile(path) as zf:
        names = {n for n in zf.namelist() if not n.endswith("/")}
        if "SKILL.md" not in names:
            return [f"{path.name}: SKILL.md missing at archive root"], warnings
        text = zf.read("SKILL.md").decode("utf-8")
        refs_in_zip = {n for n in names if n.startswith("references/")}

    fm = parse_frontmatter(text)
    name = fm.get("name", "")
    if not name:
        errors.append(f"{path.name}: frontmatter has no name")
    elif name != slug:
        errors.append(f"{path.name}: name {name!r} does not match archive slug {slug!r}")
    elif not SLUG.match(name):
        errors.append(f"{path.name}: name is not a valid slug")

    description = fm.get("description", "")
    if not description:
        errors.append(f"{path.name}: frontmatter has no description")
    elif len(description) > 1024:
        errors.append(f"{path.name}: description is {len(description)} chars (max 1024)")

    if fm.get("license") != "MIT":
        errors.append(f"{path.name}: license: MIT missing from frontmatter")

    lines = text.splitlines()
    if len(lines) > MAX_LINES:
        errors.append(f"{path.name}: SKILL.md is {len(lines)} lines (limit {MAX_LINES})")
    elif len(lines) > WARN_LINES:
        warnings.append(f"{path.name}: SKILL.md is {len(lines)} lines (soft budget {WARN_LINES})")

    for pointer in sorted(set(REF_POINTER.findall(text))):
        if pointer not in refs_in_zip:
            errors.append(f"{path.name}: {pointer} referenced but not shipped")
    for ref in sorted(refs_in_zip):
        if ref not in text:
            warnings.append(f"{path.name}: {ref} shipped but never referenced")

    if "cat .sourcesquid/context.md" in text:
        warnings.append(f"{path.name}: bash-only context read (not portable)")

    metadata = text
    if "volatility: high" in metadata and "⚠ Data currency" not in text:
        errors.append(f"{path.name}: volatile skill lacks a data-currency notice")
    if "disclaimer: true" in metadata and "⚠ Not professional advice" not in text:
        errors.append(f"{path.name}: legal-impact skill lacks an advice disclaimer")

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=".", help="repository root")
    ap.add_argument("--strict", action="store_true", help="warnings fail the run")
    args = ap.parse_args(argv)

    root = Path(args.root)
    archives = sorted(root.glob("skill-*.zip"))
    if not archives:
        print(f"no skill-*.zip found under {root}", file=sys.stderr)
        return 1

    total_errors = 0
    total_warnings = 0
    for path in archives:
        errors, warnings = check_archive(path)
        total_errors += len(errors)
        total_warnings += len(warnings)
        for message in errors:
            print(f"ERROR  {message}")
        for message in warnings:
            print(f"WARN   {message}")

    print(f"\n{len(archives)} archives · {total_errors} errors · {total_warnings} warnings")
    if total_errors or (args.strict and total_warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
