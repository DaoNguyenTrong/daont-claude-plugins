# Quality Kit

Use the repository root. Read applicable project instructions, CI definitions, test manifests and relevant context notes. The requested scope takes precedence. For a change review cover the target merge base through HEAD plus staged, unstaged and untracked source. Use Git Ship's resolved target when supplied. If the base cannot be resolved, report incomplete scope. Never commit, push, publish, deploy or auto-fix.

## init

Identify documented checks and architectural rules with citations. Write only `.claude/quality-kit.json` with optional arrays of nonempty strings `checks` (required local verification commands) and `rules` (review criteria). Preserve existing entries. Exclude release, install, publishing and mutation steps. Do not duplicate gate.mandatory. If evidence conflicts or the file is invalid, report the conflict before editing. Verify the resulting plan with the helper below and show the diff.

## check

1. Run `python3 "$PLUGIN_ROOT/templates/plan.py"` from the repo root. It combines Release Kit gate.mandatory and Quality Kit checks. Stop on invalid configuration. Include additional mandatory project checks and focused tests for the affected behavior. Inspect commands and their scripts for unsafe side effects before running. Block and explain any unsafe or unavailable requirement.
2. Apply the configured rules and project conventions to the change. Reuse Superpowers or Git Ship review evidence for identical content, base and scope. Inspect only uncovered rules or changed areas and affected dependencies. Do not invoke Git Ship or start a second general review.
3. Execute each distinct verification command once from the root. Reuse passing evidence only for the same content, command, environment and scope. Record command, exit status and concise failure evidence. If a required check fails, cannot run or changes reviewed content, return BLOCKED immediately. Preserve user edits. Report absent tests explicitly.
4. Use the report format below. Return BLOCKED for unresolved blocking findings or incomplete required evidence, otherwise PASS. Never mark an unrun check passed.

## audit

Use the same helper and review reuse rules. Inspect the requested modules or the change by default. Trace dependencies and representative callers to verify architecture boundaries and recurring maintenance issues. Separate pre-existing debt from regressions. Distinguish required rule violations from suggestions. Cite concrete impact and a minimal remedy. Do not execute checks or edit files.

## report

Summarize existing evidence only. Show scope, revision and pending changes, required checks with results, remaining gaps and findings ordered by severity. For each finding cite `path:line`, violated rule, impact and suggested remedy. For infrastructure failures without a source location cite the command and failing step instead. Mark missing or stale evidence unverified. Never claim success from an empty report.
