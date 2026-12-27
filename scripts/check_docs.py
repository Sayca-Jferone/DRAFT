#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sayca Jason FERONE <legal@saycalabs.com>
# SPDX-License-Identifier: Apache-2.0
"""Check that internal links resolve and that every version stamp agrees.

Usage: python3 scripts/check_docs.py

Links: the target file or folder must exist. Heading anchors and external
links are not checked here (`make links` covers external links).
Versions: `skills/draft/version` is the reference. The archives in
`AI-skills/` are never edited, so they are skipped.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIPPED = {".git", "AI-skills", "dist"}
FENCE_RE = re.compile(r"^```.*?^```", re.S | re.M)
TITLE = r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?"
LINK_RE = re.compile(
    rf"\]\(([^)\s]+){TITLE}\s*\)|(?:href|src)=\"([^\"]+)\""
)
EXTERNAL_RE = re.compile(r"[a-z][a-z0-9+.-]*:", re.IGNORECASE)
NUMBER = r"(\d+\.\d+\.\d+)"
BADGE = rf"badge/DRAFT-v{NUMBER}-"
STAMP = rf"^> Version: `DRAFT v{NUMBER}`"
STAMPS = [
    ("README.md", BADGE),
    ("README.md", rf"^  version = \{{{NUMBER}\}}"),
    ("README.fr.md", BADGE),
    ("METHOD.md", STAMP),
    ("GLOSSARY.md", STAMP),
    ("CHANGELOG.md", rf"^## \[{NUMBER}\]"),
    ("CITATION.cff", rf"^version: {NUMBER}$"),
    (".github/CONTRIBUTING.md", STAMP),
    (".github/CONTRIBUTING.md", rf"\(currently `v{NUMBER}`\)"),
    ("skills/draft/SKILL.md", rf"^  version: \"{NUMBER}\""),
]


def markdown_files(root: Path) -> list[Path]:
    """List the maintained Markdown files, sorted."""
    return sorted(
        path for path in root.rglob("*.md")
        if path.relative_to(root).parts[0] not in SKIPPED
    )


def dead_links(root: Path) -> list[str]:
    """Return one error per internal link whose target does not exist."""
    errors: list[str] = []
    for path in markdown_files(root):
        body = FENCE_RE.sub("", path.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(body):
            link = match.group(1) or match.group(2)
            target = unquote(link.partition("#")[0])
            if not target or EXTERNAL_RE.match(link):
                continue
            if not (path.parent / target).exists():
                errors.append(f"{path.relative_to(root)}: dead link {link}")
    return errors


def version_errors(root: Path) -> list[str]:
    """Return one error per stamp that differs from the skill version."""
    raw = (root / "skills/draft/version").read_text(encoding="utf-8")
    expected = raw.strip().replace("-", ".")
    errors: list[str] = []
    for name, pattern in STAMPS:
        text = (root / name).read_text(encoding="utf-8")
        match = re.search(pattern, text, re.M)
        if match is None:
            errors.append(f"{name}: no version stamp /{pattern}/")
        elif match.group(1) != expected:
            errors.append(f"{name}: {match.group(1)}, expected {expected}")
    return errors


def main() -> int:
    """Print every error and return the exit code."""
    errors = dead_links(ROOT) + version_errors(ROOT)
    for error in errors:
        print(f"DOCS: {error}")
    if errors:
        print(f"FAIL: {len(errors)} error(s)")
        return 1
    print("OK: internal links resolve, version stamps agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
