# report-kit

Draft daily, weekly and sprint reports from Git, Plane and read-only Jenkins evidence.

Install with `claude plugin install report-kit@daont-claude-plugins` or use the [Codex instructions](../../README.md#codex). Requires Python 3.

| Claude Code | Codex | Purpose |
| --- | --- | --- |
| `/report-kit:report-daily` | `$report-daily` | Draft a daily activity report with source links. |
| `/report-kit:report-weekly` | `$report-weekly` | Draft a weekly progress and risk report with source links. |
| `/report-kit:report-sprint` | `$report-sprint` | Draft a Plane sprint report with Git and Jenkins evidence. |

Example: `$report-weekly 2026-12-07 Asia/Ho_Chi_Minh`. Provide a Jenkins job path to include builds. Sprint reports use the project's `.claude/plane-kit.json`. Missing sources are shown as gaps. The [workflow](workflow.md) returns a draft in chat and never schedules delivery.
