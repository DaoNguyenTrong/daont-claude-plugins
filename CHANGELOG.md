# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [v2.3.0] - 2026-12-12

### Added

- Teams can use git-ship to review changes and open PRs on either platform. ([#20](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/20))
- Teams can maintain project notes, plan daily tasks, audit sprints and monitor Jenkins builds in read-only mode. ([#21](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/21))
- Teams can check repository rules and draft daily, weekly and sprint reports from Git, Plane and Jenkins. ([#22](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/22))

### Changed

- New Plane tasks now require a sprint, the current user as assignee, a priority and an AI-assisted effort estimate. ([#18](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/18))
- git-mr now creates new pull requests without confirmation unless you ask to review the draft first. ([#18](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/18))
- Releases now select the version and compile the changelog automatically, then request one approval for the production merge and tag. ([#19](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/19))

### Removed

- Automatic pull requests to sync production changes back into development were removed. ([#19](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/19))

### Fixed

- Marketplace releases no longer bump every plugin, so users update only plugins whose versions changed. ([#25](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/25))

## [v2.2.0] - 2026-12-02

### Added

- plane-kit config keys `ciStage` and `ciTags` set the GitLab job's stage and runner tags, and a commitlint template checks the work item footer. ([#16](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/16))

### Changed

- `/plane-init` shows a diff before replacing a hand-written Plane setup and repoints an existing commit hook instead of adding a second one. ([#16](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/16))

## [v2.1.1] - 2026-12-02

### Changed

- Release changelogs now link every PR/MR number and version heading to its page or compare view. ([#14](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/14))

## [v2.1.0] - 2026-10-29

### Added

- plane-kit plugin with a `plane-task` skill, `/plane-init` and `/plane-sync-ci` commands, and a CI script linking MRs/PRs to Plane work items on GitLab and GitHub. ([#12](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/12))
- `git-mr` puts a `Plane: <ID>` line at the top of the description when `.claude/plane-kit.json` exists. ([#12](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/12))

## [v2.0.2] - 2026-10-22

### Added

- `git-mr` adds project-defined description sections after Review through `prExtraSections`. ([#10](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/10))
- `git-sync` and `git-mr` push a rebased work branch with a lease on its previous head (`pushAfterRebase`). ([#10](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/10))
- `git-release` routes every change to `dev` through PRs/MRs and leaves merging them to a gated command (`devWrites`, `devMergeCommand`). ([#10](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/10))
- `git-commit` commits only the paths passed, and otherwise flags changes that look unrelated before committing. ([#10](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/10))

### Changed

- `git-commit` named a branch cut from `dev` `feature/`, `fix/` or `chore/` by change type instead of always `feature/` (`branchPrefixes`). ([#10](https://github.com/DaoNguyenTrong/daont-claude-plugins/pull/10))

## [v2.0.1] - 2026-10-20

### Changed

- `git-mr` describes the gated merge path for docs-only PRs/MRs instead of a blanket "never merge" rule, so the command's instructions match how projects actually merge.

## [v2.0.0] - 2026-09-20

### Added

- `git-mr` opens a PR/MR for your branch with a short description: a summary, the `## Changelog` section the release changelog is built from, and a review checklist ticked only for facts it verified.
- `git-release` compiles the release changelog from the merged PRs/MRs and shows it for review before anything is written.
- `git-release` requires `dev` to contain `main` before cutting a release, so the changelog on `dev` always has every released version.
- Commit messages, PR/MR titles and descriptions, and changelog entries are always written in English, whatever language you talk to the commands in.

### Changed

- `git-commit` no longer writes to `## [Unreleased]`; entries now come from PR/MR descriptions, so parallel branches no longer conflict on `CHANGELOG.md`. Add the `## Changelog` section to your PR/MR template when upgrading.
- The release changelog is written on `release/vX.Y.Z` and dated on the day you ship, instead of being finalized on `dev` when the release branch is cut.
- Entries left under `## [Unreleased]` are folded into the next release automatically.

## [v1.1.0] - 2026-09-19

### Added

- An interrupted release can be resumed: if the PR/MR merged but the tag was not pushed, running `git-release` again finishes the tag instead of opening a second PR/MR.
- `prCli: "none"` supports any git host: you merge the PR/MR yourself and the skill verifies the merge before tagging.
- `git-release` asks for confirmation before merging to production and pushing the tag.
- `versionFiles` bumps any JSON version file (`package.json`, `plugin.json`, ...) to match the release tag.
- Config options for the remote name, tag prefix, annotated tags and QA branch names.
- Automated checks (`scripts/validate.py`, run in CI) cover the schema, the config examples and the git commands used by the prompts.
- The repository releases itself with `git-release`, so `plugin.json` is bumped before each tag.

### Changed

- `git-commit` and `git-sync` read branch names and the changelog path from `.claude/release-kit.json`, and fall back to defaults when it is missing.
- `git-sync` fast-forwards the integration, QA, `release/*` and production branches instead of rebasing them.
- Hotfix branches are checked for unreleased `dev` commits directly, so re-entering a hotfix no longer risks a false stop.
- Hotfix releases bump every version file, not only when the fix touches the frontend.
- `frontendVersionFile` and `frontendVersionBumpCmd` are deprecated in favor of `versionFiles`.
- Commit messages use the co-author trailer from your environment instead of a hardcoded model name.
- The latest-tag lookup skips pre-release and non-version tags, and a release stops if its tag or `release/*` branch already exists.

### Fixed

- `git-sync` no longer rebases a `fix/*` branch cut from `release/*` or a QA branch onto `dev`, which pulled unreleased work into the release.
- `git-sync` now restores your stash when a rebase is aborted.
- A queued merge (such as GitLab auto-merge) is no longer tagged before it has actually merged.
- Releases no longer fail when `dev` is protected: the changelog commit goes through a PR/MR.
- Plugin updates now reach installed copies, because the version in `plugin.json` matches the release tag.
- The plugin manifest now reports version 1.0.0, matching the release tag instead of 0.1.0.
- The marketplace manifest's `$schema` now points to a working URL, so editors can validate it.

## [v1.0.0] - 2026-09-18

### Added

- `release-kit` plugin, published through the `daont-claude-plugins` marketplace, bundling a release skill and two git commands.
- `git-release` skill that cuts a release branch for QA stabilization, then merges to production and tags the version. Quick releases and hotfixes are also supported.
- Per-project release configuration in `.claude/release-kit.json`, with GitHub (`gh`) and GitLab (`glab`) support and a JSON schema for validation.
- Hotfix branches can use any `hotfix/*` name; only the git tag has to carry the version.
- `git-commit` command that checks branch safety, groups changes into conventional commits, and updates the changelog.
- `git-commit` starts a `feature/`, `fix/` or `hotfix/` branch depending on where you are: `dev`/`develop`, `testing`/`staging`, or `main`/`master`.
- `git-sync` command that pulls the latest changes and rebases the current branch onto its base branch, with stash handling and conflict and divergence warnings.

[Unreleased]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v2.3.0...HEAD
[v2.3.0]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v2.2.0...v2.3.0
[v2.2.0]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v2.1.1...v2.2.0
[v2.1.1]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v2.1.0...v2.1.1
[v2.1.0]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v2.0.2...v2.1.0
[v2.0.2]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v2.0.1...v2.0.2
[v2.0.1]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v2.0.0...v2.0.1
[v2.0.0]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v1.1.0...v2.0.0
[v1.1.0]: https://github.com/DaoNguyenTrong/daont-claude-plugins/compare/v1.0.0...v1.1.0
[v1.0.0]: https://github.com/DaoNguyenTrong/daont-claude-plugins/releases/tag/v1.0.0
