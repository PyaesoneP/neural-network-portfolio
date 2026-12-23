#!/usr/bin/env python3
"""Keep index.html's no-JavaScript list and node count in step with network.json.

    python scripts/sync_content.py          # rewrite index.html
    python scripts/sync_content.py --check  # exit 1 if it is out of date (CI)
"""

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render_list(network):
    pad = " " * 12
    out = []
    for layer in network["layers"]:
        out += [f"{pad}<h3>{html.escape(layer['label'], quote=False)}</h3>", f"{pad}<ul>"]
        for node in layer["nodes"]:
            links = "".join(
                f' <a href="{html.escape(link["url"])}">{html.escape(link["label"])}</a>'
                for link in node.get("links", [])
            )
            out.append(f"{pad}    <li>{html.escape(node['name'], quote=False)}{links}</li>")
        out.append(f"{pad}</ul>")
    return "\n".join(out)


def sync(page, network):
    body = render_list(network)
    page, lists = re.subn(
        r"(as a list:</p>\n).*?(\n        </div>\n    </noscript>)",
        lambda m: m.group(1) + body + m.group(2), page, flags=re.S)
    count = sum(len(layer["nodes"]) for layer in network["layers"])
    page, stats = re.subn(
        r'(<span class="stat-value">)\d+(</span><span class="stat-label">Nodes</span>)',
        rf"\g<1>{count}\g<2>", page)
    if (lists, stats) != (1, 1):
        raise SystemExit("index.html no longer has the markup this script fills in")
    return page


def main():
    path = ROOT / "index.html"
    before = path.read_text(encoding="utf-8")
    network = json.loads((ROOT / "data/network.json").read_text(encoding="utf-8"))
    after = sync(before, network)
    if "--check" in sys.argv[1:]:
        if before != after:
            raise SystemExit("index.html is out of date: run python scripts/sync_content.py")
        return
    path.write_text(after, encoding="utf-8")


if __name__ == "__main__":
    main()
