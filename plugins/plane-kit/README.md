# plane-kit

Plane work-item workflow shared across projects: the `plane-task` skill, daily planning, task and sprint commands, and a CI script (vendored into each repo) that links MRs/PRs to Plane work items.

## Install

```bash
claude plugin marketplace add DaoNguyenTrong/daont-claude-plugins
claude plugin install plane-kit@daont-claude-plugins
```

Then run `/plane-init` in the project and set `PLANE_API_KEY` (a masked CI variable on GitLab, a repository secret on GitHub; never committed).

After every `claude plugin update`, run `/plane-sync-ci` to refresh the files vendored into the repo.

## Components

| Name | Kind | What it does |
| --- | --- | --- |
| `plane-task` | skill | How an agent works with Plane work items: find the item, move it, branch, link MRs/PRs, write items. |
| `plane-init` | command | Creates `.claude/plane-kit.json`, vendors the CI script, template and hook into the repo. |
| `plane-sync-ci` | command | Compares vendored files with the plugin's version and updates them after a diff. |

| `plane-today` | command | List my open work, highlighting deadlines and sprint membership. |
| `plane-start` | command | Resolve a task, reuse its checkout and apply allowed state changes. |
| `plane-audit` | command | Report sprint data gaps and open work without a cycle. |

Use `/plane-kit:plane-start ACME-42` in Claude Code or `$plane-start ACME-42` in Codex. Use the same prefixes for `plane-today` and `plane-audit`. Both reports are read-only.

## Configuration

`.claude/plane-kit.json`, validated by `plane-kit.schema.json`:

```json
{
  "identifier": "ACME",
  "projectId": "54c5b126-c344-42ef-a1db-82b20c1763d8",
  "workspaceSlug": "acme",
  "baseUrl": "https://plane.example.com",
  "host": "gitlab"
}
```

| Key | Required | Meaning |
| --- | --- | --- |
| `identifier` | yes | Work item prefix, for example `ACME`. |
| `projectId` | yes | Project UUID. |
| `workspaceSlug` | yes | Workspace slug. |
| `baseUrl` | yes | Plane URL. |
| `host` | yes | `gitlab` or `github`. |
| `devBranch` | no | Default `dev`. |
| `readyState` | no | Default `Ready For Testing`. |
| `movableStates` | no | Default `["Backlog","Todo","In Progress"]`. |
| `agentMaySet` | no | Narrows the agent's state policy; `Done` is never allowed. |
| `language` | no | Default `vi`. |
| `branchPattern` | no | Default `{feature,fix,chore}/<identifier-lowercase>-<n>-<slug>`. |
| `ciStage` | no | GitLab only: stage of the `plane-sync` job. Unset: the runner's default stage. |
| `ciTags` | no | GitLab only: runner tags of the `plane-sync` job. Unset: no tags. |

## Migrating from a hand-written setup

When a repo already has its own Plane sync script, CI job or `Refs:` hook:

1. Write `.claude/plane-kit.json` with the same identifier, project, workspace and URL the old setup used, plus `ciStage`/`ciTags` if the old job pinned a stage or runner.
2. Run `/plane-init`. For each existing file without a plane-kit marker it shows the diff and asks before replacing it, so the old behaviour is visible before it goes.
3. If `lefthook.yml` already runs another `plane-ref` script, let `/plane-init` repoint it instead of adding a second hook (two hooks add `Refs:` twice).
4. Delete the old script, its tests and the old hook script; the plugin's own tests cover the vendored copy.
5. Open one test MR with a work item id: the link and comment are posted once, and a re-run adds nothing.

## Manual checks

Run once per host before a release; record results here.

- [ ] `/plane-init` on an empty GitLab repo and on an empty GitHub repo (files written, markers present, settings merged, no key printed).
- [ ] `/plane-sync-ci` when the vendored files are older than the plugin (diff shown, only agreed files written; a hand-edited file at the same version is flagged as locally modified).
- [ ] `/plane-init` on a repo with a hand-written Plane setup (diff shown, nothing replaced without agreement, hook repointed, no duplicate `Refs:`).
- [ ] A real MR/PR with and without a work item id: link and comment posted once, re-run adds nothing, no id logs and exits 0.
