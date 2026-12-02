import json
import os
import subprocess
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.dirname(HERE)
BASE = {"identifier": "ACME", "baseUrl": "https://plane.example.com", "workspaceSlug": "acme", "readyState": "Ready For Testing",
        "movableStates": "Backlog,Todo,In Progress", "devBranch": "dev", "pluginVersion": "0.2.0"}


def render(text, values):
    """Giống quy tắc của /plane-init: dòng còn khóa tùy chọn chưa đặt bị bỏ cả dòng."""
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return "".join(line for line in text.splitlines(keepends=True) if "{{ci" not in line)


def read(*parts):
    with open(os.path.join(TEMPLATES, *parts), encoding="utf-8") as handle:
        return handle.read()


class GitlabTemplateTests(unittest.TestCase):
    def test_stage_and_tags_are_rendered_when_set(self):
        text = render(read("gitlab", "plane.yml"), {**BASE, "ciStage": "build-testing", "ciTags": "vdc-git-wpa,fast"})
        self.assertIn("  stage: build-testing\n", text)
        self.assertIn("  tags: [vdc-git-wpa,fast]\n", text)
        self.assertNotIn("{{", text)

    def test_lines_are_dropped_when_unset(self):
        text = render(read("gitlab", "plane.yml"), BASE)
        body = "".join(line for line in text.splitlines(keepends=True) if not line.startswith("#"))
        self.assertNotIn("stage:", body)
        self.assertNotIn("tags:", body)
        self.assertNotIn("{{", text)

    def test_rendered_file_is_valid_yaml_with_the_expected_job(self):
        try:
            import yaml
        except ImportError:
            self.skipTest("PyYAML chưa cài")
        data = yaml.safe_load(render(read("gitlab", "plane.yml"), {**BASE, "ciStage": "build-testing", "ciTags": "vdc-git-wpa"}))
        job = data["plane-sync"]
        self.assertEqual(job["stage"], "build-testing")
        self.assertEqual(job["tags"], ["vdc-git-wpa"])
        self.assertEqual(job["variables"]["PLANE_IDENTIFIER"], "ACME")


class CommitlintTemplateTests(unittest.TestCase):
    def evaluate(self, type_, references):
        script = (
            "const c = require(process.argv[1]);"
            "const r = c.plugins[0].rules['plane-ref']({type: process.argv[2], references: JSON.parse(process.argv[3])});"
            "console.log(JSON.stringify([r, c.parserPreset.parserOpts.issuePrefixes]))"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "commitlint.config.js")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(render(read("commitlint-plane-ref.js"), BASE))
            result = subprocess.run(["node", "-e", script, path, type_, json.dumps(references)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def setUp(self):
        try:
            subprocess.run(["node", "--version"], capture_output=True, check=True)
        except (FileNotFoundError, subprocess.CalledProcessError):
            self.skipTest("node chưa cài")

    def test_feat_without_reference_is_flagged(self):
        verdict, prefixes = self.evaluate("feat", [])
        self.assertFalse(verdict[0])
        self.assertIn("ACME-", verdict[1])
        self.assertEqual(prefixes, ["ACME-"])

    def test_feat_with_reference_passes(self):
        self.assertTrue(self.evaluate("feat", [{"prefix": "ACME-", "issue": "1"}])[0][0])

    def test_docs_without_reference_passes(self):
        self.assertTrue(self.evaluate("docs", [])[0][0])


if __name__ == "__main__":
    unittest.main()
