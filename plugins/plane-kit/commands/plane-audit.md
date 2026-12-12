---
description: "Audit a Plane sprint and identify open work missing sprint assignment."
---

Read only. Follow the plane-task scope and pagination rules for `.claude/plane-kit.json`. If missing, suggest /plane-init and stop. Skip all implementation steps.

1. Resolve an explicit cycle ID or exact name in `{{projectId}}`, otherwise use `cycle list` with status=current. If none or multiple match, ask which cycle to audit. Do not select by list order.
2. Page through `cycle list_workitems` for this cycle. Group unique items by actual state. Flag missing assignees, priority absent or none, missing estimate_point and open tasks past their target date. Check for absent description or acceptance criteria using the full description. Retrieve omitted fields before reporting gaps. Treat inaccessible fields as unknown.
3. Separately run `workitem list` for the project with `pql='stateGroup IN openStates()'`. Verify each candidate's cycle membership before reporting missing sprint. Exclude work assigned to other cycles. Absence from the selected cycle alone proves nothing.
4. Report project, cycle, state totals, affected IDs with reasons and suggested fixes. Keep unassigned-to-cycle work outside sprint totals. Mark partial reads and unresolved memberships. Never change tasks, Git or post comments.
