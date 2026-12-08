"""Regression checks for the local development handoff."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


C = load("ticket_context", SKILL / "scripts/ticket_context.py")
P = load("planning_fixture", SKILL.parent / "project-planning/tests/test_contract.py")


class ContextChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.data = P.fixture()
        for source in self.data["sources"]:
            path = self.root / source["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"approved")
        self.path = self.root / "PLANNING-CONTRACT.json"

    def run_context(self, selector="2"):
        self.path.write_text(json.dumps(self.data), encoding="utf-8")
        return C.context(self.path, self.root, selector)

    def test_selected_context(self):
        result = self.run_context("#2")
        self.assertEqual(result["ticket"]["key"], "TICKET-002")
        self.assertEqual(result["remote_readiness"], "unverified")
        self.assertEqual(result["dependencies_to_verify"][0]["issue"]["number"], 1)
        self.assertEqual([x["ref"] for x in result["items"]], ["FEAT-002"])
        self.assertEqual([x["id"] for x in result["changes"]], ["CHANGE-002"])
        self.assertEqual(result, self.run_context("TICKET-002"))

    def test_not_ready(self):
        self.data["handoff"]["development_ready"] = False
        with self.assertRaisesRegex(ValueError, "not development_ready"):
            self.run_context()

    def test_ticket_not_ready(self):
        self.data["tickets"][1]["agent_ready"] = False
        with self.assertRaisesRegex(ValueError, "not agent_ready"):
            self.run_context()

    def test_unknown_ticket(self):
        with self.assertRaisesRegex(ValueError, "exactly one"):
            self.run_context("999")

    def test_source_drift(self):
        (self.root / "MVP.md").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "source digest changed"):
            self.run_context()

    def test_read_only(self):
        self.run_context()
        before = self.path.read_bytes()
        C.context(self.path, self.root, "1")
        self.assertEqual(self.path.read_bytes(), before)

    def test_contract_outside_root(self):
        with tempfile.TemporaryDirectory() as outside:
            path = Path(outside) / "plan.json"
            path.write_text(json.dumps(self.data), encoding="utf-8")
            with self.assertRaises(ValueError):
                C.context(path, self.root, "1")


if __name__ == "__main__":
    unittest.main(verbosity=2)

