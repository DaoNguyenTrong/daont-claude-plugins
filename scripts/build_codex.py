"""Export the Claude marketplace as installable Codex plugins."""
import json
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "build/codex"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n")


def build(output):
    marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    plugins = []
    for entry in marketplace["plugins"]:
        if entry["source"] != f"./plugins/{entry['name']}" or Path(entry["name"]).name != entry["name"]:
            raise ValueError(f"Invalid local plugin path: {entry['source']}")
        source = ROOT / entry["source"]
        dest = output / entry["source"]
        for folder in (".claude-plugin", "skills", "templates"):
            if (source / folder).is_dir():
                shutil.copytree(source / folder, dest / folder,
                                ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.local.json", "results"))
        for file in [*source.glob("*.schema.json"), *source.glob("*.md")]:
            shutil.copy2(file, dest / file.name)
        manifest = json.loads((dest / ".claude-plugin/plugin.json").read_text())
        write_json(dest / ".codex-plugin/plugin.json", dict(manifest, skills="./skills/"))
        for command in sorted((source / "commands").glob("*.md")):
            skill = dest / "skills" / command.stem
            skill.mkdir(parents=True)
            text = command.read_text()
            if not text.startswith("---\n"):
                raise ValueError(f"Missing frontmatter in {command}")
            (skill / "SKILL.md").write_text(f"---\nname: {command.stem}\n" + text[4:])
        plugins.append({
            "name": entry["name"],
            "source": {"source": "local", "path": entry["source"]},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": "Developer Tools",
        })
    write_json(output / ".agents/plugins/marketplace.json", {"name": marketplace["name"], "plugins": plugins})


if __name__ == "__main__":
    OUTPUT.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT.parent) as temp:
        build(Path(temp))
        if OUTPUT.exists():
            if not (OUTPUT / ".agents/plugins/marketplace.json").is_file():
                raise SystemExit(f"Refusing to replace unknown directory {OUTPUT}")
            shutil.rmtree(OUTPUT)
        Path(temp).rename(OUTPUT)
    print(OUTPUT)
