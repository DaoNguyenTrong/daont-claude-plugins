---
description: "On explicit git-ship requests, review and verify the current work, commit pending changes and open a PR/MR. Never merge or release."
---

# Git Ship

Run only on explicit request. This selects the PR option in Superpowers' finishing workflow. Skip the options menu. Keep the worktree. Never merge, tag, deploy or invoke git-release.

1. Read the bundled git-commit and git-mr instructions and resolve their shared project settings. Use the current worktree. Inspect git status, staged and unstaged diffs and untracked files. Stop on detached HEAD, unresolved conflicts, production, QA, release/* or hotfix/* branches. On the integration branch with pending changes, apply git-commit's branch creation and base recording before review. On a clean integration branch, stop. Reuse an existing work branch and its recorded base. Respect an identified Plane task's branch name and Refs trailer.
2. Fetch the configured remote and resolve the target using git-mr. Check commits and diff against that target. If there are no pending changes and no commits to merge, stop. Review the complete change against the requirements, including existing commits and pending files. Reuse a matching Superpowers review or perform the review directly. Report blocking findings with file locations and stop before committing or pushing. Stop if the changes include secrets, including staged files or outgoing commits.
3. When quality-check is installed, use it once for this step with the review from step 2. Otherwise include any checks and rules in `.claude/quality-kit.json` directly. Stop if configured requirements cannot be resolved. In either path, run the project's required checks (including gate.mandatory when configured) and relevant tests. Reuse passing results only for identical content and scope. Stop on a failed or unavailable required check or if verification modifies the reviewed content. If no tests exist, report that limitation.
4. With pending changes, run git-commit once on the prepared branch. Skip its next-step suggestion. With a clean worktree, keep the existing commits. Stop on failure, unexpected changes from hooks or remaining uncommitted files.
5. Run git-mr once. Follow its checks for an existing PR/MR, confirmation for updates, manual fallback and push restrictions. Create a new PR/MR without a confirmation prompt. Apply its exact-HEAD rule for test evidence. When Plane tracking applies, follow plane-task for the linked task once. Report the link or manual instructions and stop before any merge or cleanup.

Claude Code commands live in this plugin's commands/ directory. In Codex, read the sibling git-commit and git-mr SKILL.md files. Do not call git-ship recursively.
