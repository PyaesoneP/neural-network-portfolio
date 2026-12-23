"""Checks on the portfolio's data and what the page needs to show it."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NETWORK = json.loads((ROOT / "data/network.json").read_text(encoding="utf-8"))
NODES = [node for layer in NETWORK["layers"] for node in layer["nodes"]]


class ContentTests(unittest.TestCase):
    def test_nodes_are_complete_and_unique(self):
        ids = [n["id"] for n in NODES]
        self.assertEqual(len(ids), len(set(ids)))
        for n in NODES:
            for key in ("name", "icon", "description", "tags", "activation", "year"):
                self.assertTrue(n.get(key), f"{n['id']} has no {key}")
            self.assertTrue(0 < n["activation"] <= 1, n["id"])

    def test_connections_join_real_nodes_once(self):
        ids = {n["id"] for n in NODES}
        pairs = [(c["from"], c["to"]) for c in NETWORK["connections"]]
        self.assertEqual(len(pairs), len(set(pairs)))
        for a, b in pairs:
            self.assertIn(a, ids)
            self.assertIn(b, ids)

    def test_every_icon_is_in_the_css_subset(self):
        css = (ROOT / "css/fa-subset.css").read_text(encoding="utf-8")
        for n in NODES:
            for icon in n["icon"].split():
                self.assertRegex(css, re.escape("." + icon) + r"(?![\w-])", f"{n['id']}: {icon}")

    def test_links_are_https(self):
        for n in NODES:
            for link in n.get("links", []):
                self.assertTrue(link["label"])
                self.assertTrue(link["url"].startswith("https://"), link["url"])

    def test_index_matches_the_data(self):
        done = subprocess.run([sys.executable, ROOT / "scripts/sync_content.py", "--check"],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)


if __name__ == "__main__":
    unittest.main()
