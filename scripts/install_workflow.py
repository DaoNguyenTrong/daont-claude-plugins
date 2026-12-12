"""Install the shared Superpowers rules in one project's agent instructions."""
import argparse
from pathlib import Path

RULES = Path(__file__).resolve().parents[1] / "plugins/release-kit/superpowers.md"
START = "<!-- daont-workflow:start -->"
END = "<!-- daont-workflow:end -->"


def install(project):
    block = f"{START}\n{RULES.read_text().strip()}\n{END}"
    updates = {}
    for name in ("AGENTS.md", "CLAUDE.md"):
        path = project / name
        if path.is_symlink():
            raise ValueError(f"Refusing to edit symlink: {path}")
        old = path.read_bytes().decode() if path.exists() else ""
        if START not in old and END not in old:
            new = old + ("\n\n" if old else "") + block + "\n"
        elif old.count(START) == old.count(END) == 1 and old.index(START) < old.index(END):
            new = old.partition(START)[0] + block + old.partition(END)[2]
        else:
            raise ValueError(f"Check workflow markers in {path}")
        if new != old:
            updates[path] = new
    for path, text in updates.items():
        path.write_bytes(text.encode())
        print(f"Updated {path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    install(parser.parse_args().project)
