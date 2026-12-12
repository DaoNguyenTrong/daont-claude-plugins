# context-kit

Install with `claude plugin install context-kit@daont-claude-plugins` or follow the [Codex build instructions](../../README.md#codex). Use a Git repository with at least one commit and Python 3.

| Claude Code | Codex | Result |
| --- | --- | --- |
| `/context-kit:context-init` | `$context-init` | Create architecture and convention notes under `.claude/context/`. |
| `/context-kit:context-update` | `$context-update` | Refresh affected notes using the saved revision and working tree. |
| `/context-kit:context-check` | `$context-check` | Report stale claims without writing files. |

The agent follows [workflow.md](workflow.md) and verifies claims against source. The Python helper lists review inputs only. CodeGraph is optional. Share the notes and revision together after reviewing the diff.
