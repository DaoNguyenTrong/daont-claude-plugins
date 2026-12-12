import subprocess
import tempfile
import unittest
from pathlib import Path

from build_codex import ROOT, build


class ContextTests(unittest.TestCase):
    def test_export(self):
        with tempfile.TemporaryDirectory() as temp:
            build(Path(temp))
            plugin = Path(temp) / "plugins/context-kit"
            for action in ("init", "update", "check"):
                prompt = plugin / f"skills/context-{action}/SKILL.md"
                self.assertIn("workflow.md", prompt.read_text())
            for path in ("workflow.md", "templates/changes.py"):
                self.assertEqual((plugin / path).read_bytes(), (ROOT / "plugins/context-kit" / path).read_bytes())

    def test_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            repo = Path(temp)

            def run(*args):
                return subprocess.run(args, cwd=repo, capture_output=True, text=True, check=True).stdout

            def changes():
                return run("python3", ROOT / "plugins/context-kit/templates/changes.py")

            run("git", "init", "-q")
            source = repo / "app.py"
            source.write_text("x = 1")
            run("git", "add", "app.py")
            run("git", "-c", "user.name=Test", "-c", "user.email=t@example.org", "commit", "-qm", "init")
            self.assertIn("full review", changes())
            folder = repo / ".claude/context"
            folder.mkdir(parents=True)
            (folder / "revision").write_text(run("git", "rev-parse", "HEAD"))
            self.assertIn("Git only", changes())
            (repo / ".codegraph").mkdir()
            self.assertIn("CodeGraph", changes())
            source.unlink()
            (repo / "new.py").touch()
            run("git", "add", "new.py")
            output = changes()
            self.assertIn("D\tapp.py", output)
            self.assertIn("A\tnew.py", output)
            self.assertNotIn("revision", output)
            (folder / "revision").write_text("--help")
            self.assertIn("full review", changes())


if __name__ == "__main__":
    unittest.main()
