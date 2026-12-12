---
name: plane-task
description: Use when starting, doing or finishing a coding task tracked in Plane — finding the work item, moving it to In Progress, cutting the branch, linking the MR/PR, writing a new item. Driven by the project's .claude/plane-kit.json. Examples: "work on ACME-42", "create a Plane item for this", "open the MR for this task"
---

# Plane Task Tracking

Applies to **every** coding task in a repo that has `.claude/plane-kit.json`. The tracker is the shared view of what is being built right now — an item left in `Todo` while its code is already merged makes the board useless to everyone else.

Read `.claude/plane-kit.json` first. If it is missing, tell the user to run `/plane-init` and stop using this skill.

Project: identifier `{{identifier}}`, id `{{projectId}}` (the workspace may hold other projects; never operate on a different one by accident). The code host is `{{host}}`: say "MR" for `gitlab` and "PR" for `github`.

## Project scope

For all Plane commands, verify the connected workspace against `workspaceSlug` and the host against `baseUrl`. Use `project retrieve` with `project_id={{projectId}}` and verify the identifier. Stop on mismatch or unverifiable scope. Scope every project query to that ID, verify returned items belong to it and follow every cursor. Deduplicate by UUID. Report incomplete reads explicitly.

## Before writing code

1. Resolve a supplied ID with `workitem retrieve_by_identifier`. Reject another project's prefix. For titles use project-scoped `workitem list` and confirm ambiguous matches. Without an ID or title, list candidates with `pql='assignee = currentUser() AND stateGroup IN openStates()'` and **confirm the match with the user**. If none match, ask. Never create a work item unprompted.
2. Read the description, acceptance criteria and state. Stop on closed items or unclear requirements. Do not change the assignee.
3. Run `git worktree list --porcelain`, inspect local branches and query the configured remote heads. Match the exact task token case-insensitively (ACME-4 must not match ACME-42). Count local and tracking copies of the same branch once. Stop on ambiguous matches or failed lookup. Use its existing worktree, otherwise reuse the local branch or track the remote branch under the same name. Never switch a dirty checkout, discard changes or create an extra worktree without consent.
4. Only when no match exists, branch from the agreed base (default `{{devBranch}}`) using `{{branchPattern}}` (default `{feature,fix,chore}/<identifier-lowercase>-<n>-<slug>`). Record `git config branch.<new-branch>.releaseKitBase <base>` for a new branch. Preserve existing bases. Verify the active branch and path before updating Plane. Keep the hook's `Refs: {{identifier}}-<n>` trailer.
5. Only when implementation starts and `agentMaySet` permits, move an eligible Backlog or Todo item to `In Progress` using the state rules below. Skip an identical state. Never regress later states unless explicitly reopening returned work. Verify any update with `workitem retrieve`. On failure report the branch and remaining state change, then retry on that branch only.

## Writing a new work item

Create an item only when asked. Use this template for Feature, Bug, Improvement and Chore. Write concisely for testers and product owners in `{{language}}` (default Vietnamese). Translate the headings when the project uses another language.

**Title:** `[Module] Nội dung công việc`, e.g. `[Order] Sửa lỗi hiển thị sai tổng tiền`. Use the matching existing Plane label for the task type. Omit the type from the title. If no label clearly matches, leave it unset.

**Description:** Render this structure as HTML in `description_html`, preserving headings, lists and unchecked acceptance criteria.

```markdown
## Mô tả
Nêu vấn đề và kết quả mong muốn trong 1–3 câu. Với Bug, thêm bước tái hiện khi cần.

## Điều kiện nghiệm thu
- [ ] Kết quả mong đợi có thể kiểm chứng.
```

- Use both sections. Write one checkbox per expected outcome.
- Keep implementation details out of business tasks. Include technical names only when needed to identify something on screen.
- Set parent only when supplied or obvious. Set other labels and dates only on request.

### Required fields for every new item

Resolve all four before creation. If any cannot be resolved, stop before creating and ask only for the missing information.

- **Sprint:** Use the cycle the user explicitly requested, otherwise the project's current cycle (`cycle list` with `status=current`). If none or several match, ask which sprint to use.
- **Assignee:** Always use the authenticated Plane user (`member me`) as the sole assignee.
- **Priority:** Assess impact and urgency. Use `urgent` for critical incidents requiring immediate action, `high` for major impact or blocked work, `medium` for routine work and `low` for minor, deferrable changes. Never use `none`.
- **Estimate:** Get the project's active scale with `project_estimate retrieve` and `project_estimate list_points`. Assume efficient AI use for analysis, implementation and test generation. Estimate the remaining effort, including review, test execution, integration and unresolved risks. Choose the smallest existing point that covers that effort, using comparable AI-assisted tasks when available. For small, well-defined changes with quick verification, default to the lowest applicable point.

Pass `assignees`, `priority` and the selected `estimate_point` ID to `workitem create`. Immediately add the new item ID to the resolved cycle with `cycle manage_workitems` (`add_ids`). Verify the fields with `workitem retrieve` and membership with `cycle list_workitems` before reporting success. If assignment or verification fails, report the existing item ID and what remains unresolved. Retry on that item only.

## Linking the MR/PR to the item

The link is carried by the id:

- **Branch** `…/<identifier-lowercase>-<n>-…`, **commit** trailer `Refs: {{identifier}}-<n>`, and **MR/PR description** whose first line is `Plane: {{identifier}}-<n>` (comma-separate several). Creating an MR/PR from the CLI can bypass the host's description template, so write that line yourself.
- The `plane-sync` CI job reads those ids and adds the MR/PR link plus a comment to each item on open/update, merge into `{{devBranch}}`, and release tag.
- On merge into `{{devBranch}}` it also moves the MR/PR's **own** items — the ids in the branch name or title — from `Backlog`/`Todo`/`In Progress` (`{{movableStates}}`) to **`{{readyState}}`**. Ids that appear only in a commit's `Refs:` are commented on, never moved. An item already past that point keeps its state.
- So an MR/PR that covers only part of an item would flip it too early: split the item into children with one MR/PR each, and name the branch after the child.

## After finishing

Finishing the code and getting tests green does **not** move the item, and neither does creating the MR/PR — it stays `In Progress` until the change is merged into `{{devBranch}}`. Then `plane-sync` moves it to `{{readyState}}`; don't move it yourself beforehand.

When the user asks to create the MR/PR, post a short comment in `{{language}}` (`workitem_comment create`) on the item saying what was implemented and which branch/commit carries it — the tester needs to know where to look.

**Hotfix** straight into the production branch is the exception: CI does not move it. Move it to `{{readyState}}` yourself when the user asks for the hotfix MR/PR (if `ready` is allowed).

If the work spans several items, transition each one as its own scope completes; don't flip a parent while its children are still open.

## States this agent may set

`{{agentMaySet}}` can only narrow this table, never widen it:

| Token | State | When |
| --- | --- | --- |
| `inProgress` | `In Progress` | Implementation started; also when reopening an item after the tester sent it back, so the next merge moves it to `{{readyState}}` again |
| `ready` | `{{readyState}}` | Only for a hotfix MR/PR into the production branch, or when `plane-sync` could not run (no `PLANE_API_KEY`, job failed — check its log) and the change has been merged into `{{devBranch}}` |

Everything else is somebody else's call:

- Never set `Done`: it is business acceptance and requires explicit product-owner confirmation — passing tests are never enough.
- `Testing`, `Pending`, `Cancelled`, `Backlog` — only when the user explicitly asks.

## Mechanics

- `workitem update`'s `state` field takes a **UUID**, and state ids are per-project. Resolve the name at update time with `state list` (`project_id={{projectId}}`) — do not hardcode state UUIDs in code, docs or memory; they are cheap to look up and wrong after any board edit.
- Match state names exactly as the board spells them (for example `Ready For Testing`, capital `F`); a case-insensitive guess can miss.
