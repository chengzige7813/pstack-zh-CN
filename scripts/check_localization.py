#!/usr/bin/env python3
"""Validate localized Agent Skills metadata and local Markdown links."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
FENCE_RE = re.compile(r"(?ms)^```.*?^```[ \t]*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
NAME_RE = re.compile(r"(?m)^name:\s*([a-z0-9-]+)\s*$")
DESCRIPTION_RE = re.compile(r"(?m)^description:\s*\S")


def markdown_without_fences(text: str) -> str:
    return FENCE_RE.sub("", text)


def heading_slugs(text: str) -> set[str]:
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    for line in text.splitlines():
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if not match:
            continue
        title = re.sub(r"`([^`]*)`", r"\1", match.group(1))
        title = re.sub(r"[*_~]", "", title)
        title = html.unescape(title).lower()
        base = re.sub(r"[^\w -]", "", title, flags=re.UNICODE)
        base = re.sub(r"\s+", "-", base.strip())
        ordinal = counts.get(base, 0)
        counts[base] = ordinal + 1
        slugs.add(base if ordinal == 0 else f"{base}-{ordinal}")
    return slugs


def check_skill_metadata() -> list[str]:
    errors: list[str] = []
    for skill_file in sorted(SKILLS_DIR.rglob("SKILL.md")):
        text = skill_file.read_text(encoding="utf-8-sig")
        relative = skill_file.relative_to(ROOT).as_posix()
        if not text.startswith("---\n"):
            errors.append(f"{relative}: missing YAML frontmatter")
            continue
        frontmatter = text.split("---", 2)[1]
        name_match = NAME_RE.search(frontmatter)
        if not name_match:
            errors.append(f"{relative}: missing or invalid name")
        elif name_match.group(1) != skill_file.parent.name:
            errors.append(
                f"{relative}: name {name_match.group(1)!r} does not match directory"
            )
        if not DESCRIPTION_RE.search(frontmatter):
            errors.append(f"{relative}: missing description")
    return errors


def check_links() -> list[str]:
    errors: list[str] = []
    for source in sorted(ROOT.rglob("*.md")):
        if ".git" in source.parts:
            continue
        text = source.read_text(encoding="utf-8-sig")
        searchable = markdown_without_fences(text)
        for match in LINK_RE.finditer(searchable):
            target = match.group(1).split()[0].strip("<>")
            if target.startswith(("https://", "http://", "mailto:", "data:")):
                continue
            path_part, separator, fragment = target.partition("#")
            if path_part:
                destination = (source.parent / unquote(path_part)).resolve()
                if not destination.exists():
                    line = searchable.count("\n", 0, match.start()) + 1
                    errors.append(
                        f"{source.relative_to(ROOT).as_posix()}:{line}: "
                        f"missing link target {target}"
                    )
                    continue
            else:
                destination = source

            if separator and fragment and destination.is_file():
                if destination.suffix.lower() not in {".md", ".markdown"}:
                    continue
                headings = heading_slugs(destination.read_text(encoding="utf-8-sig"))
                anchor = unquote(fragment).lower()
                if anchor not in headings:
                    line = searchable.count("\n", 0, match.start()) + 1
                    errors.append(
                        f"{source.relative_to(ROOT).as_posix()}:{line}: "
                        f"missing anchor #{fragment} in "
                        f"{destination.relative_to(ROOT).as_posix()}"
                    )
    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print(f"ERROR: skills directory not found: {SKILLS_DIR}", file=sys.stderr)
        return 2
    errors = check_skill_metadata() + check_links()
    if errors:
        print("\n".join(errors))
        print(f"Localization checks failed: {len(errors)} issue(s).")
        return 1
    count = sum(1 for _ in SKILLS_DIR.rglob("SKILL.md"))
    print(f"Localization checks passed: {count} skills and all local links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
