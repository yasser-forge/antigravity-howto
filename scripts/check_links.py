#!/usr/bin/env python3
"""Verify all relative Markdown links across the repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CODE_FENCE_RE = re.compile(r"```.*?```", flags=re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")


def check_file(md_path: Path) -> list[str]:
    text = CODE_FENCE_RE.sub("", md_path.read_text(encoding="utf-8"))
    text = INLINE_CODE_RE.sub("", text)
    errors: list[str] = []
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip().split()[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        rel_path = target.split("#", 1)[0]
        if not rel_path:
            continue
        resolved = (md_path.parent / rel_path).resolve()
        if not resolved.exists():
            errors.append(f"{md_path.relative_to(ROOT)}: broken link -> {raw_target}")
    return errors


def main() -> int:
    md_files = [
        p for p in ROOT.rglob("*.md")
        if not any(part in {"site", ".git", ".venv", "venv"} for part in p.parts)
    ]
    all_errors: list[str] = []
    for md_file in sorted(md_files):
        all_errors.extend(check_file(md_file))

    if all_errors:
        print("\n".join(all_errors), file=sys.stderr)
        print(f"\nFound {len(all_errors)} broken link(s).", file=sys.stderr)
        return 1

    print(f"Checked {len(md_files)} Markdown files: all relative links are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
