---
description: "Show my open Plane work with today's deadlines and current sprint membership."
---

Read only. Follow the plane-task scope checks in `.claude/plane-kit.json` before querying. If missing, suggest /plane-init and stop. Use only the project verification and pagination rules, never the implementation steps.

1. Run `workitem list` with `project_id={{projectId}}` and `pql='assignee = currentUser() AND stateGroup IN openStates()'`. Use the project's timezone for today, falling back to the user's timezone and showing the date used.
2. Resolve the current sprint with `cycle list` (same project, status=current). Join `cycle list_workitems` by UUID. With no current sprint or multiple matches, still show deadlines and explain why membership is unresolved.
3. Show each item once in order: overdue, due today, in progress, other current sprint work, remaining open work. Sort each group by priority then target date, missing dates last. Include ID, title, state, priority, deadline and sprint. Distinguish an empty result from query failure. Do not start tasks or modify Git.
