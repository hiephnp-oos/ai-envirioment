import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

from scripts.route import MODES, route

ROOT = Path(__file__).resolve().parents[1]


class RoutingTests(unittest.TestCase):
    def test_commands(self):
        for prefix, expected in [("pm:", "answer"), ("pm only:", "rewrite"),
                                 ("Pm critique:", "critique"), ("pm pick:", "pick")]:
            result = route("  " + prefix + " Đo A:\n  giữ B")
            self.assertEqual(result["mode"], expected)
            self.assertEqual(result["draft"], "Đo A:\n  giữ B")
            self.assertEqual(len(result["instructions"]), 2)
            for path in result["instructions"]:
                self.assertTrue((ROOT / path).is_file())

    def test_direct(self):
        for message in ["PM: meeting", "Discuss pm: here", "Estimate cost"]:
            self.assertEqual(route(message)["mode"], "direct")
            self.assertEqual(route(message)["instructions"], ["AGENTS.md"])

    def test_clarify(self):
        for message in ["", "pm: ", "pm only:\n", "pm unknown: run"]:
            self.assertEqual(route(message)["mode"], "clarify")

    def test_cli_classifies_without_execution(self):
        with tempfile.TemporaryDirectory() as folder:
            output = subprocess.check_output(
                [sys.executable, str(ROOT / "scripts/route.py")],
                input="pm only: touch demo.txt", text=True, cwd=folder)
            self.assertEqual(json.loads(output)["mode"], "rewrite")
            self.assertFalse(list(Path(folder).iterdir()))

    def test_shared_contract(self):
        self.assertIn("@AGENTS.md", (ROOT / "CLAUDE.md").read_text(encoding="utf-8"))
        contract = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for option, mode in MODES.items():
            prefix = ("pm " + option).rstrip() + ":"
            self.assertIn(f"`{prefix}` | {mode} |", contract)

    def test_local_links(self):
        for doc in ROOT.rglob("*.md"):
            if doc.relative_to(ROOT).parts[0] in {"workspaces", ".venv", "outputs", ".git"}:
                continue
            for link in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((doc.parent / link).is_file(), (doc, link))
