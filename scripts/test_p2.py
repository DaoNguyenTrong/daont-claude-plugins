"""Exercise P2 from the same exported resources that Codex installs."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from build_codex import ROOT, build


class P2Tests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        build(self.repo / "export")
        self.plugins = self.repo / "export/plugins"
        self.config = self.repo / ".claude"
        self.config.mkdir()

    def helper(self, name, data=None):
        script = self.plugins / name
        self.assertTrue(script.is_file(), name)
        return subprocess.run([sys.executable, script], cwd=self.repo, input=json.dumps(data),
                              capture_output=True, text=True)

    def test_quality_plan(self):
        (self.config / "release-kit.json").write_text('{"gate":{"mandatory":"make test"}}')
        quality = self.config / "quality-kit.json"
        quality.write_text('{"checks":["make test","make lint"],"rules":["Use repositories"]}')
        result = self.helper("quality-kit/templates/plan.py")
        self.assertEqual(json.loads(result.stdout), {"checks": ["make test", "make lint"],
                                                     "rules": ["Use repositories"]})
        quality.write_text('{"checks":"make test"}')
        self.assertNotEqual(self.helper("quality-kit/templates/plan.py").returncode, 0)
        quality.unlink()
        self.assertEqual(json.loads(self.helper("quality-kit/templates/plan.py").stdout)["checks"], ["make test"])

    def test_report_window(self):
        data = {"start": "2026-12-07T00:00:00+07:00", "end": "2026-12-08T00:00:00+07:00",
                "events": [], "missing": ["Jenkins"]}
        for source, key, at in [("Plane", "A-1", "17:00"), ("Git", "abc", "18:00"),
                                ("Git", "abc", "18:00"), ("Plane", "A-2", "16:59")]:
            data["events"].append(dict(source=source, id=key, at=f"2026-12-06T{at}:00+00:00",
                                       url=f"https://example.org/{key}"))
        data["events"].append(dict(source="Git", id="end", at=data["end"], url="https://example.org/end"))
        result = json.loads(self.helper("report-kit/templates/window.py", data).stdout)
        self.assertEqual([e["id"] for e in result["events"]], ["A-1", "abc"])
        self.assertEqual(result["missing"], ["Jenkins"])
        data["end"] = data["start"]
        self.assertNotEqual(self.helper("report-kit/templates/window.py", data).returncode, 0)

    def test_sprint_evidence(self):
        data = {"start": "2026-12-01T00:00:00Z", "end": "2026-12-15T00:00:00Z",
                "events": [], "missing": []}
        for source in ("Jenkins", "Git", "Plane"):
            data["events"].append(dict(source=source, id="42", at="2026-12-03T04:00:00Z",
                                       url=f"https://example.org/{source}/42"))
        result = json.loads(self.helper("report-kit/templates/window.py", data).stdout)
        self.assertEqual(result, data)
        data["events"].append(dict(data["events"][0], result="FAILURE"))
        self.assertNotEqual(self.helper("report-kit/templates/window.py", data).returncode, 0)

    def test_command_contracts(self):
        for kit, names in (("quality", ("init", "check", "audit", "report")),
                           ("report", ("daily", "weekly", "sprint"))):
            plugin = self.plugins / f"{kit}-kit"
            for name in names:
                skill = plugin / f"skills/{kit}-{name}/SKILL.md"
                self.assertIn("workflow.md", skill.read_text())
                self.assertIn(f"## {name}", (plugin / "workflow.md").read_text())
        ship = (ROOT / "plugins/release-kit/commands/git-ship.md").read_text()
        self.assertLess(ship.index("quality-check"), ship.index("run git-commit once"))
        report = (self.plugins / "report-kit/workflow.md").read_text()
        for rule in ("explicit", "recipient", "read-only", "projectId", "jobFullName", "missing"):
            self.assertIn(rule, report)


if __name__ == "__main__":
    unittest.main()
