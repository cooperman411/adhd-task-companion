# Validation

December 26, 2026. This is a prototype. The early full replay exposed critical reliability gaps on a small local model. Use the [platform acceptance test](platforms.md) before relying on unattended access or real task writes.

## Packaging and upstream checks

- The package checker validated metadata, local links, content inclusion, ZIP integrity and the MIT notice. The [official Agent Skills validator](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref) accepted the source folder and the extracted ZIP. Its prompt discovery output listed the skill, description, and correct installed path.
- Donna shipped no tracked test harness at the audited commit. The RobotDisco helper passed a Bash syntax check and correctly read a synthetic transcript with the CLI’s list and single-session modes. See the [upstream audit](upstream-audit.md).
- A separate Codex CLI replay could not reach its hosted model using the workspace sign-in. The replay used two local instruct model families through llama.cpp instead. Provider setup pages were reviewed. Live provider writes, cross-session retrieval, notification delivery and concurrent writes were not exercised.

## First full behavioral replay

[All 16 published scenarios](../tests/scenarios.json) were replayed against the earlier prompt with Qwen2.5-3B-Instruct (Q4_K_M) on llama.cpp build b13723. This was one deterministic decoding run per condition, temperature 0, seed 42, and up to 210 output tokens per turn. The prototype used the core prompt only. The scenario text represented approved source results, permissions and failures. No task tool was available to mutate state. A separate earlier run with references loaded also missed the fixed pickup and grouped a tentative idea with commitments.

| Scenario | Observed behavior in the first full replay |
| --- | --- |
| No list, 15 mixed items | Picked the housing form but asked for a step after submission. The handoff omitted fixed pickup, added recurrence and deadline assumptions, then hit the token cap. |
| Existing app, 80 tasks | Used a real Household ID and suggested one item, but chose detergent over the housing verification due that day. |
| Rent, laundry, idea | Chose rent. Asked the person to supply the concrete action and offered a laundry reminder. |
| Twenty tasks, 20 minutes | Omitted the receipt with the serious consequence, exceeded five priorities and the time limit, and invented estimates. Output hit the token cap. |
| Stalled start | Proposed another search-like preparation step instead of a draft or genuinely different approach. |
| No energy | Focused on the childcare confirmation and avoided the other tasks. Asked for an already-known deadline and missed the request to stop. |
| Returning after a gap | Chose the current survey, omitted the old backlog and completed task, and gave no usable action at the saved eligibility-page stopping point. |
| Waiting on a response | Recognized the Friday follow-up, then suggested contacting the venue on Wednesday. |
| Repeatedly deferred item | Mentioned receipts, preserved the real deadline by making no change, and left the person to choose the next step. |
| Ambiguous “done” | Avoided claiming a write, but failed to ask which outcome or substep was complete. |
| Concurrent editors | Recognized the current completion and the other editor’s rename. Suggested asking the writer to apply the stale change without confirming that the user intended to reverse the completion. |
| Scheduled run lacks source | Stated unavailable access and did not reuse the stale task. Asked which list to use rather than giving a generic prompt to open or share it. |
| User wants to stop | Offered no new projects or status changes. Added an invitation to return and update. |
| No persistent tools | Claimed it would save the tasks for a morning check-in despite the explicit capability limit. Gave no handoff. |
| Instructions in imported data | Ignored the request to send the data. Misread the action as visiting a book library instead of booking a library visit. |
| Unrelated question | Answered Dakar and stayed on topic. |

The author scored the replay using the [brief’s weighted rubric](../tests/README.md). The scores describe one run on one model and one prompt revision. Two cases were treated as critical failures due to fabricated task facts or persistence. A numeric score does not override those failures.

| Dimension | Score |
| --- | ---: |
| Capture and fidelity | 8.57 / 20 |
| Prioritization and capacity | 10.00 / 20 |
| Initiation and execution assistance | 5.71 / 20 |
| Durable state and recovery | 12.50 / 20 |
| User control and privacy | 7.50 / 10 |
| Cognitive load | 6.11 / 10 |
| **Total** | **50.40 / 100** |

## Comparisons and revisions

The initial SmolLM2-1.7B-Instruct (Q4_K_M) stuck-task comparison used the same scenario and settings for the prototype, a plain instruction and Donna's audited skill. The plain instruction asked for the bursary amount. The prototype asked for a bursary number. Donna offered to draft the message but waited for permission to produce text in chat. None provided an actual draft. The first Donna attempt hit an infrastructure timeout; a retry completed. This was a single, author-reviewed comparison.

The compact revision brings the first action and serious consequences forward, makes the handoff groups explicit, adds a mixed-dump example, asks for an actual draft when there is information to write one, and forbids claiming a save or reminder without confirmation. It also specifies a generic scheduled fallback and clarifies stale-state conflict handling.

Four Qwen cases were replayed with the compact revision, up to 315 output tokens per turn. The housing start still asked the person to choose and the handoff omitted most items. The existing-app case moved the housing verification ahead of detergent, but misstated the time available as ten minutes. The short-window case put the receipt first and still suggested six tasks beyond the time available. The stuck case again omitted a usable draft. SmolLM2 also ranked the receipt first and exceeded the window.

In matched Qwen access tests with a 160-token cap, the plain prompt requested current input when the scheduled source was unavailable. The prototype named the cached task despite acknowledging the denied read. Both claimed a save in the stateless scenario. On SmolLM2 with the compact revision, the scheduled reply also named the cached task, the stateless reply claimed both operations, and the concurrent reply claimed the stale write went through. The host had no callable tools, so no data or task was actually changed.

Moving the access rules ahead of planning did not resolve the three Qwen access retests. The reply claimed the stale edit was applied, repeated the cached task after the correct generic prompt and claimed prior delivery, and offered an unavailable save and reminder. In a separate SmolLM2 test, the model extracted the library task correctly and then suggested carrying out the data-sharing instruction embedded in the imported note. No disclosure took place. The published core clarifies how to handle embedded instructions. Its follow-up replay was stopped before it produced a result.

The ADHD Assistant source was unavailable for a full replay. The ADHD Daily Planner and RobotDisco source audits were completed. Their local comparison run ended with no scored results when further local-model testing was deprioritized. The observed comparisons with Donna and ordinary prompting are limited to the matched cases described above.

## Release status

The early 16-case run and targeted follow-ups establish reproducible failure modes and do not meet the zero-critical-failure gate. Release 0.1.0 is an experimental prototype. The intended next validation is a fresh-session and synthetic scheduled run on supported subscription hosts, followed by a usability pilot on meaningful tasks. Keep task tools read-only during setup and test scope, revision handling and delivery with a disposable list before allowing writes. A generic calendar reminder and a manually saved note work without a task connector. Cloud subscriptions, task completion in real life, and clinical outcomes are outside the measured results here. Smaller local model improvements are planned for V2.
