# quality-kit

Check repository rules and mandatory gates, audit architecture and summarize findings.

Install with `claude plugin install quality-kit@daont-claude-plugins` or use the [Codex instructions](../../README.md#codex). Requires Python 3.

| Claude Code | Codex | Purpose |
| --- | --- | --- |
| `/quality-kit:quality-init` | `$quality-init` | Document repository checks and review rules. |
| `/quality-kit:quality-check` | `$quality-check` | Verify the change against required project checks and rules. |
| `/quality-kit:quality-audit` | `$quality-audit` | Audit architecture and technical debt against project rules. |
| `/quality-kit:quality-report` | `$quality-report` | Summarize existing review and test evidence without rerunning checks. |

Run `$quality-init` to record project-specific requirements in `.claude/quality-kit.json`. Both fields are optional arrays of nonempty strings.

```json
{
  "checks": ["python3 -m unittest discover -s tests"],
  "rules": ["Keep database queries in repositories"]
}
```

The [workflow](workflow.md) also uses the existing Release Kit mandatory gate. Git Ship runs the same checks before committing. Standalone Quality Kit never commits or pushes.
