# Task source and writes

Prefer the user's established source. An existing app keeps its own labels, metadata, recurring behavior and stable identifiers. Map its workflow in the session and add a field only when the person wants it. Treat an export as an as-of view. A portable Markdown note is sufficient for a new setup.

## Minimum record for the portable note

| Field | Use |
| --- | --- |
| ID | Stable unique value within this list, prefixed with `T-` in the template. Keep it on title or status changes. |
| Title | A recognizable commitment or outcome. |
| Status | `open`, `in progress`, `waiting`, `blocked`, `delegated`, `deferred`, `done` or `dropped`. |
| Next | The next observable action when actionable, including a confirmed follow-up when appropriate. Omit if nothing is actionable. |
| Due, optional | Actual outside deadline. Use ISO date and, when important, time and offset. Preserve vague dates literally in context until clarified. |
| Review, optional | Agreed date to revisit or follow up. A review date is neither a deadline nor an activated reminder. |
| Context, optional | Minimum details to resume, such as the dependency, handoff recipient, estimated effort, project or original source. |

Waiting means expecting a response or event. Delegated means someone else has actually accepted or been assigned the work, with a follow-up if agreed. A draft request leaves delegation pending. Blocked means a prerequisite keeps work from moving. Deferred means intentionally set aside. Done means the tracked outcome was reached. Dropped means the commitment ended without completion. Someday ideas and reference context sit outside editable commitments unless promoted by the user. Keep existing provider rules for recurrence and preserve available version history. In a plain note, keep done and dropped records until the person approves archiving or removal. In a plain note, keep the confirmed occurrence and any next agreed instance distinct.

## Access and updates

| Access established | Behavior |
| --- | --- |
| Current source with authorized read and write | Read narrowly, make the smallest permitted change, then verify the resulting record. Summarize only what changed. |
| Current source with read only | Use it to plan. Prepare a small edit by ID when requested and label it as pending. |
| Export or pasted list | Note its freshness if known. Provide a patch or handoff the person can save. Reconcile against the current source before applying it. |
| No source access | Work from what the person tells you. Keep a session view and offer a copyable handoff at a useful stopping point. |
| Failed or partial read | Say what is missing. Do not infer completion, an empty list, or stale items as today's work. |

Keep private task files and configuration outside any distributable or public repository. Record only useful information, and avoid including secrets or raw correspondence in tasks. Sensitive items can use a private label that still tells the person how to resume. A preference to never retain something applies to your own use. Host retention and deletion tools determine what can be removed.

## One source, multiple agents

1. Agree on the exact source and scope. For plain files or connectors with unconditional updates, use one designated writer for shared state. Other agents can read and make proposed edits. Avoid parallel edits, including changes made by a shared sync client or a person during the write window.
2. If the provider supports atomic revision checks, read the record and its revision immediately before submitting a narrow change by ID. Use a conditional update, such as an API revision precondition, and use idempotency keys for creates where supported. File rename alone prevents a torn write but does not prevent lost updates. A read followed by an unconditional write is not a revision check.
3. If a version changed, re-read and compare the affected fields. Preserve unrelated edits. If someone changed the same field or the task is newly completed, ask or leave the proposal pending. Never reopen or overwrite a newer state based on an older snapshot. Use the original operation key when retrying a supported create. If retry safety is unknown, look for the existing item before attempting anything further.
4. On timeout or partial success, re-read and report what is confirmed, what failed and what is uncertain. Do not claim success or reapply the whole batch. For an exclusive local Markdown file, make a narrow edit and read it back. If exclusive write access can't be established, return a proposed edit instead.

## Copyable continuation

Include the current item and next move, other confirmed commitments that matter, completion or blockers helpful for resuming, and any pending updates. Label the timestamp, source and whether this is a snapshot or an unsaved proposal. Preserve IDs where available. Include a complete list on request or provide separate batches with an explicit coverage note. Leave out personal details that the next session doesn't need.
