# deploy-kit

Read-only Jenkins monitoring for every environment including production. Install with `claude plugin install deploy-kit@daont-claude-plugins` or follow the [Codex instructions](../../README.md#codex). Connect Jenkins MCP with a read-only account. These prompts restrict agent behavior but cannot revoke permissions granted by Jenkins.

| Claude Code | Codex | Scope |
| --- | --- | --- |
| `/deploy-kit:deploy-status` | `$deploy-status` | Requested or latest build |
| `/deploy-kit:deploy-history` | `$deploy-history` | Ten recent builds |
| `/deploy-kit:deploy-watch` | `$deploy-watch` | One build, every 30 seconds for up to 10 minutes by default |
| `/deploy-kit:deploy-logs` | `$deploy-logs` | Error evidence and suggested investigation |

Supply a full job path, for example `$deploy-watch folder/api 42`. Watching ends with the session. No job controls, deployments, retries, rollbacks or configuration changes are included.
