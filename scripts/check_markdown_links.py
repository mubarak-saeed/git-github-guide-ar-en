#!/usr/bin/env python3
"""Check that relative links in Markdown files point to existing files.

External URLs (http/https/mailto) and pure anchors are skipped, so the
check needs no network access and never fails on a third-party outage.
Exits with status 1 and prints every broken link when one is found.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCED_CODE_RE = re.compile(r"^(```|~~~).*?^\1\s*$", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]*`")


def main() -> int:
    broken: list[str] = []
    checked = 0
    for md_file in sorted(ROOT.rglob("*.md")):
        if ".git" in md_file.parts:
            continue
        text = md_file.read_text(encoding="utf-8")
        # Links shown as examples inside code are not real links.
        text = FENCED_CODE_RE.sub("", text)
        text = INLINE_CODE_RE.sub("", text)
        for target in LINK_RE.findall(text):
            parsed = urlparse(target)
            if parsed.scheme in {"http", "https", "mailto"} or target.startswith("#"):
                continue
            path_part = unquote(parsed.path)
            if not path_part:
                continue
            checked += 1
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                broken.append(
                    f"{md_file.relative_to(ROOT)}: broken link -> {target}"
                )
    if broken:
        print("\n".join(broken))
        print(f"\n{len(broken)} broken relative link(s) found.")
        return 1
    print(f"OK: {checked} relative links checked, none broken.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
