#!/usr/bin/env python3
"""Check relative Markdown links in tracked docs outside archived .omo evidence."""

from __future__ import annotations

import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_PREFIX = ".omo/"
_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
_INLINE_CODE_RE = re.compile(r"`[^`]*`")


def tracked_markdown(root: Path) -> list[Path]:
    output = subprocess.run(
        ["git", "-C", str(root), "ls-files", "*.md"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return [
        root / line
        for line in output.splitlines()
        if line and not line.startswith(ARCHIVE_PREFIX)
    ]


def broken_links(root: Path) -> list[str]:
    broken: list[str] = []
    for source in tracked_markdown(root):
        text = source.read_text(encoding="utf-8", errors="ignore")
        in_fence = False
        for number, line in enumerate(text.splitlines(), start=1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            line = _INLINE_CODE_RE.sub("", line)
            for match in _LINK_RE.finditer(line):
                raw = match.group(1).strip()
                if raw.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = urllib.parse.unquote(raw.split("#", 1)[0].strip())
                if not target or "<" in target or ">" in target or "{{" in target:
                    continue
                if not (source.parent / target).exists():
                    broken.append(f"{source.relative_to(root)}:{number}: {raw}")
    return broken


def main() -> int:
    issues = broken_links(ROOT)
    if issues:
        for issue in issues:
            print(issue)
        print(f"broken relative links: {len(issues)}", file=sys.stderr)
        return 1
    print(f"OK: {len(tracked_markdown(ROOT))} tracked Markdown files have no broken relative links (excluding .omo/)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
