# Task List and Updates

Use the person's existing list when possible. Keep its labels, fields, recurrence rules, and task IDs. Add a field only if the person wants it. Treat an export as a copy from a specific time. A Markdown note is enough for a new list.

## Fields for a Markdown List

| Field | Use |
| --- | --- |
| ID | A unique value for the task. The template uses the prefix `T-`. Keep the ID when you change the title or status. |
| Title | A name the person can recognize. |
| Status | `open`, `in progress`, `waiting`, `blocked`, `delegated`, `deferred`, `done`, or `dropped`. |
| Next | The next action the person can take or a confirmed follow-up. Leave it blank if no action is available. |
| Due, optional | The actual deadline. Use a date in `YYYY-MM-DD` format. Add the time and offset if they matter. If a date is unclear, keep the original words in Context until you can confirm it. |
| Review, optional | The agreed date to revisit the task. Set reminders separately. |
| Context, optional | The details needed to resume, such as what the task depends on, who took it on, or where it came from. |

| Status | When to Use It |
| --- | --- |
| Waiting | You expect a reply or an event. |
| Delegated | Someone accepted the task or received the assignment. A draft request leaves it pending. |
| Blocked | Something must happen before work can continue. |
| Deferred | The person chose to set the task aside. |
| Done | The person or assistant completed the outcome. |
| Dropped | The person ended the commitment without completing it. |

Keep someday ideas and reference notes separate from commitments unless the person chooses to take them on. Preserve existing recurrence rules and available version history. In a Markdown note, record a completed occurrence separately from the next one. Keep done and dropped records until the person approves removal or an archive.

## Read and Update the List

| Access | What to Do |
| --- | --- |
| Current list with read and write access | Read the part you need. Make the smallest permitted change. Check the record and report what changed. |
| Current list with read access | Use it to plan. If the person asks for a change, give the task ID and label the change as pending. |
| Export or pasted list | Say when the copy was current, if you know. Give the person an update they can save. Check it against the current list before you apply it. |
| No list access | Work from what the person tells you. Offer a note they can copy when they are ready to stop. |
| Failed or partial read | Say which part is missing. Use only facts you can confirm. |

Keep private task files and settings out of public repositories and install packages. Record only what helps the person act. Store secrets and private messages somewhere suitable, separate from the task. Use a discreet title for a sensitive item. If the person asks you to forget something, stop using it. Check the app's deletion tools before you say it is deleted.

## Share a List Between Agents

1. Agree on the exact list and the permitted fields. Use one writer for plain files or tools that accept an update regardless of version. Other agents can read and propose changes. Include the person and any sync tool when you check for other writers.
2. If the provider can check the revision and apply the edit in one operation, read the current record and revision. Send the smallest change by task ID. Require the same revision at write time. If the provider supports a request key for new tasks, use it to prevent duplicates. A file rename alone cannot protect newer edits from an older writer.
3. If the revision has changed, read the record again. Compare the affected fields and keep unrelated edits. If a field changed or someone marked the task done, ask before you apply your change. Leave the proposal pending if the conflict remains. When retrying a supported create operation, reuse the request key. If the tool cannot safely retry, check for the task first.
4. After a timeout or partial success, read the records again. Say which changes worked, which failed, and which you could not confirm. Retry only the changes that still need to happen. For a local Markdown file, make a small edit and read it back if you are the only writer. Otherwise, give a proposed edit.

## Prepare a Note for Next Time

Include the current task and its next action. Add other confirmed commitments, blockers, and pending changes that matter. Say when the note was made and where the information came from. Label it as a copy or proposed update. Keep task IDs if available. If the person asks for a full list, include every item or say exactly which items each part covers. Leave out personal details the next chat will not need.
