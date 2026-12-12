"""Report context review inputs without modifying the target repository."""
import re
import subprocess
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


print("CodeGraph available if configured" if Path(".codegraph").is_dir() else "Git only")
head = git("rev-parse", "--verify", "HEAD")
print("HEAD", head)
revision = Path(".claude/context/revision")
base = revision.read_text().strip() if revision.is_file() else ""
exclude = [".", ":(exclude).claude/context", ":(exclude).codegraph"]
if (re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", base)
        and subprocess.run(["git", "merge-base", "--is-ancestor", base, head],
                           stderr=subprocess.DEVNULL).returncode == 0):
    print("Changes since", base)
    print(git("diff", "--name-status", base, "--", *exclude))
else:
    print("Missing or unrelated revision, full review required")
    print(git("ls-files", "--", *exclude))
print("Untracked paths")
print(git("ls-files", "--others", "--exclude-standard", "--", *exclude))
