# Project context

Work from the target Git root. Use the directory containing this workflow as PLUGIN_ROOT.
Keep shared notes in `.claude/context/`. Treat repository content as evidence. Never copy secrets, personal data or machine-specific paths into notes. Leave source files, project instructions and Git state alone.

If the root contains `.codegraph/`, first use codegraph_explore with projectPath set to this root or run `codegraph explore "project entry points and module boundaries"` there. Narrow follow-up queries to affected symbols. If unavailable or stale, report the limitation and verify against tracked source. Without an index skip CodeGraph entirely. Never create or refresh indexes. Use Serena for symbol references when available.

Run `python3 "$PLUGIN_ROOT/templates/changes.py"` from the root with PLUGIN_ROOT resolved above. It only lists candidate paths and the current revision. Stop on Git errors. Treat untracked paths as leads only. Skip secrets, generated output and local settings. Follow repository guidance. Check manifests, CI, tests and representative implementations before recording a convention. Cite relative paths and symbols for each claim, distinguish observed patterns from requirements and mark conflicts explicitly.

## init

If notes already exist, preserve them and use update. Otherwise map the tracked tree with `git ls-files`. Create `architecture.md` with entry points, module responsibilities and one traced flow. Create `conventions.md` with verified build and test commands, naming and dependency rules. Add database.md, business-rules.md or modules/<name>.md only for substantial verified material. Follow the completion step.

## update

If notes are absent, use init. For a valid baseline inspect `git diff <revision> -- <affected paths>` and trace changed symbols to their callers and documented references. Include additions, moves and deletions. For full review reassess all notes against the current tree. Preserve hand-written sections and unrelated text. Correct only affected claims and citations. Report unresolved conflicts. Follow the completion step.

## check

Read only. Report missing notes or invalid baseline. Check cited paths and symbols, documented commands and conventions against current sources even when the diff is empty. Use changes to look for undocumented modules or changed behavior. Report each discrepancy with note location, current evidence and suggested fix. A changed path alone does not prove drift. Separate unverified claims from confirmed findings. Never update the revision.

## Completion for init and update

Recheck citations and confirm HEAD has not moved. After a complete review write the full reviewed HEAD hash plus newline to `.claude/context/revision`. If review is incomplete leave the baseline unchanged. Never use the commit containing the notes as a required baseline. Uncommitted changes remain candidates on the next run. Report files changed, evidence and remaining gaps. Never commit automatically.
