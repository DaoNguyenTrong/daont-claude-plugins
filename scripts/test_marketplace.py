"""Integration checks for shared prompts and the generated marketplace."""
import json
import tempfile
import unittest
from pathlib import Path

from build_codex import ROOT, build
from install_workflow import START, END, install


class MarketplaceTests(unittest.TestCase):
    def test_rules_preserve_local_instructions(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            agents = project / "AGENTS.md"
            agents.write_text(f"before\n{START}\nold\n{END}\nafter\n")
            install(project)
            expected = (project / "CLAUDE.md").read_text()
            install(project)
            self.assertEqual(agents.read_text(), "before\n" + expected + "after\n")
            for name in ("AGENTS.md", "CLAUDE.md"):
                self.assertIn(expected.strip(), (ROOT / name).read_text())
                self.assertEqual((project / name).read_text().count(START), 1)

    def test_malformed_markers_abort_before_writing(self):
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp)
            (project / "CLAUDE.md").write_text(START)
            with self.assertRaises(ValueError):
                install(project)
            self.assertFalse((project / "AGENTS.md").exists())

    def test_export_preserves_plugins(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            build(output)
            original = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
            catalog = json.loads((output / ".agents/plugins/marketplace.json").read_text())
            self.assertEqual(catalog["name"], original["name"])
            self.assertEqual([p["name"] for p in catalog["plugins"]], [p["name"] for p in original["plugins"]])
            for entry in catalog["plugins"]:
                path = entry["source"]["path"]
                src, dst = ROOT / path, output / path
                manifest = json.loads((src / ".claude-plugin/plugin.json").read_text())
                self.assertEqual(json.loads((dst / ".codex-plugin/plugin.json").read_text()),
                                 dict(manifest, skills="./skills/"))
                for cmd in (src / "commands").glob("*.md"):
                    skill = dst / "skills" / cmd.stem / "SKILL.md"
                    self.assertEqual(skill.read_text(), f"---\nname: {cmd.stem}\n" + cmd.read_text()[4:])
                for resource in [*src.glob("skills/*/SKILL.md"), *src.glob("*.schema.json"),
                                 *src.glob("templates/plane_sync.py"), *src.glob("templates/*/*.yml")]:
                    self.assertEqual(resource.read_bytes(), (dst / resource.relative_to(src)).read_bytes())

    def test_deploy_read_only(self):
        commands = ROOT / "plugins/deploy-kit/commands"
        expected = {
            "deploy-status": ("getBuild", "building", "result"),
            "deploy-history": ("getJob", "builds["),
            "deploy-logs": ("searchBuildLog", "redact", "getTestResults"),
            "deploy-watch": ("getBuild", "buildNumber", "timeout", "SUCCESS", "FAILURE"),
        }
        self.assertEqual({p.stem for p in commands.glob("*.md")}, set(expected))
        for name, terms in expected.items():
            prompt = (commands / f"{name}.md").read_text()
            for term in ("Read only", "jobFullName", "Never modify", *terms):
                self.assertIn(term, prompt)
            self.assertNotRegex(prompt, r"triggerBuild|cancelBuild|rebuildBuild|replayBuild|updateBuild|createPipeline|scanMultibranchPipeline")

    def test_ship_boundaries(self):
        ship = (ROOT / "plugins/release-kit/commands/git-ship.md").read_text()
        self.assertLess(ship.index("gate.mandatory"), ship.index("run git-commit once"))
        self.assertLess(ship.index("run git-commit once"), ship.index("Run git-mr once"))
        for rule in ("Never merge", "Stop on detached HEAD", "confirmation for updates",
                     "Stop on a failed", "keep the existing commits", "manual fallback"):
            self.assertIn(rule, ship)


if __name__ == "__main__":
    unittest.main()
