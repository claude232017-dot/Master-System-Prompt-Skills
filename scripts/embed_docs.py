#!/usr/bin/env python3
"""Sync the doc blocks embedded in index.html with their source files.

index.html embeds the toolkit's references and templates as
<script type="text/plain" data-src="PATH"> blocks so the page works with no
server and no network. This script re-reads each PATH and rewrites the block's
content. Run it from the repo root after editing anything under references/
or templates/:

    python3 scripts/embed_docs.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"

BLOCK = re.compile(
    r'(<script type="text/plain" data-src="([^"]+)">)(.*?)(</script>)',
    re.S,
)


def main() -> int:
    html = INDEX.read_text()
    updated = []

    def replace(m: re.Match) -> str:
        path = ROOT / m.group(2)
        content = path.read_text()
        if "</script" in content:
            sys.exit(f"error: {m.group(2)} contains '</script' and cannot be embedded")
        updated.append(m.group(2))
        return f"{m.group(1)}\n{content}{m.group(4)}"

    new_html = BLOCK.sub(replace, html)
    if not updated:
        sys.exit("error: no data-src blocks found in index.html")
    INDEX.write_text(new_html)
    print("embedded:", ", ".join(updated))
    return 0


if __name__ == "__main__":
    sys.exit(main())
