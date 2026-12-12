<!-- daont-workflow:start -->
## Superpowers and the daont marketplace

- When Superpowers is available, use it for design, planning, implementation, TDD, debugging and review. Keep required design approvals. Follow project rules on delegation and worktree consent.
- In Plane projects, use plane-task for task identity, branch naming and state. Reuse the task branch and its worktree. Check git worktree list before creating either. Preserve the configured releaseKitBase. Never create a second branch for the same task.
- Follow release-kit branch checks and Conventional Commits for all commits, including implementation tasks. Preserve Plane Refs trailers. Do not repeat commits already made during implementation.
- Explicit git-ship or git-mr requests select the PR option in finishing-a-development-branch. Skip its menu and use the requested release-kit workflow exactly once. Keep the worktree for feedback. git-commit alone does not authorize a push.
- Reuse review and verification only for the same content and scope. Keep mandatory checks and report any missing evidence. Never publish work as a side effect of finishing a plan.
- Only git-release handles production releases. Require explicit approval before production merge and tagging. Leave production-to-development synchronization to the user.
<!-- daont-workflow:end -->
