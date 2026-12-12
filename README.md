# daont-claude-plugins

Personal Claude Code marketplace.

| Plugin | Description |
| --- | --- |
| [`release-kit`](./plugins/release-kit) | Release workflow — `git-release` skill (config-driven via `.claude/release-kit.json`) plus `git-commit`, `git-mr`, `git-ship` and `git-sync` commands. |
| [`plane-kit`](./plugins/plane-kit) | Plan daily work, start tasks, audit sprints and sync MR/PR activity to Plane. |
| [`context-kit`](./plugins/context-kit) | Document architecture and conventions, update from Git changes and check for stale documentation. |
| [`deploy-kit`](./plugins/deploy-kit) | Read-only Jenkins build monitoring, history and failure analysis. |
| [`quality-kit`](./plugins/quality-kit) | Check repository rules and mandatory gates, audit architecture and summarize findings. |
| [`report-kit`](./plugins/report-kit) | Draft daily, weekly and sprint reports from Git, Plane and read-only Jenkins evidence. |

## Use

```bash
claude plugin marketplace add DaoNguyenTrong/daont-claude-plugins
claude plugin install release-kit@daont-claude-plugins
```

Or, per project, commit `extraKnownMarketplaces` + `enabledPlugins` to
`.claude/settings.json` — see each plugin's README.

Install Plane support with `claude plugin install plane-kit@daont-claude-plugins`.

## Codex

From the marketplace checkout, build a local Codex marketplace from the same plugin sources. The build replaces the generated `build/codex` directory. Keep custom files elsewhere.

```bash
python3 scripts/build_codex.py
codex plugin marketplace add "$PWD/build/codex"
codex plugin add release-kit@daont-claude-plugins
codex plugin add plane-kit@daont-claude-plugins
codex plugin add context-kit@daont-claude-plugins
codex plugin add deploy-kit@daont-claude-plugins
codex plugin add quality-kit@daont-claude-plugins
codex plugin add report-kit@daont-claude-plugins
```

After pulling changes, rebuild and repeat the plugin add commands. Restart the agent session. Use one installation per marketplace name. Check for older standalone skills under `~/.codex/skills` before switching. The build leaves existing personal skills, plugin settings and caches alone.

Edit commands and skills only in `plugins/`. The exporter turns each command into a named Codex skill and preserves the native skills, schemas and Plane templates. Both agents read project settings under `.claude/`.

## Superpowers

From this checkout, run `python3 scripts/install_workflow.py /path/to/project` to add the [shared rules](plugins/release-kit/superpowers.md) to AGENTS.md and CLAUDE.md. Rerun after changes. Only the marked block is maintained. Review the diff before committing it. Superpowers is optional.

Use `/release-kit:git-ship` in Claude Code or `$git-ship` in Codex to review, verify, commit and open a PR without a second completion menu. The command never merges or tags.

See the [implementation roadmap](docs/ROADMAP.md).
