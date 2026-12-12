---
description: "Begin a Plane task by ID or title, reusing its branch and worktree."
---

Use the plane-task skill's Project scope and Before writing code procedures once. Read `.claude/plane-kit.json` first. If missing, suggest /plane-init and stop.

For an ID, verify the `workitem retrieve_by_identifier` result belongs to `{{projectId}}` before any change. For a title or missing ID follow the skill's project lookup and confirmation rules. Never create an item. Reuse the task checkout and preserve releaseKitBase. Respect agentMaySet. Starting the same task again must not create another branch or repeat a state update.

Report task ID, acceptance criteria, checkout path, branch, base and verified state. Report any blocked step explicitly. This command alone does not authorize implementing, committing or publishing changes.
