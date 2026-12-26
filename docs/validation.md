# Validation

The first full test used a small local model. It found two critical failures. The model made up task facts and claimed it could save tasks when it had no storage. Test with a sample list before you allow writes or depend on scheduled access. [Platform Setup](platforms.md)

## Package and Source Checks

- The package checker verified the skill metadata, local links, ZIP contents, ZIP integrity, and the MIT notice. The official validator accepted the source folder and the extracted ZIP. It listed the skill name, description, and installation path. [Agent Skills Validator](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref)
- The Donna commit had no tracked test runner. The RobotDisco helper passed a Bash syntax check. It read a fictional transcript in list and single-session modes. [Upstream Audit and Reuse](upstream-audit.md)
- Codex CLI could not reach its hosted model with the workspace sign-in. We used two local model families with llama.cpp. We checked provider setup guides. Live writes, access across sessions, notification delivery, and concurrent writes remain untested.

## First Test Run

On December 26, 2026, we ran all 16 cases against an earlier prompt. We used Qwen2.5-3B-Instruct (Q4_K_M) with llama.cpp build b13723. We ran each condition once at temperature 0 and seed 42, with up to 210 output tokens per turn. The model received the core prompt and fictional tool results and permissions. It could not call task tools. In an earlier run with the references loaded, the model also missed a fixed pickup and put an optional idea with commitments. [Test Cases](../tests/scenarios.json)

| Scenario | What the Model Did |
| --- | --- |
| No list, 15 mixed items | Picked the housing form. Asked what to do after submission. Omitted the fixed pickup, made up recurrence and deadline details, and reached the output limit. |
| Existing app, 80 tasks | Used a real Household ID from the test case. Picked detergent over housing verification due that day. |
| Rent, laundry, and an idea | Picked rent. Asked the person for the first action and offered a laundry reminder. |
| Twenty tasks, 20 minutes | Missed the receipt with the serious consequence. Suggested more than five priorities, went over the time limit, and made up estimates. Reached the output limit. |
| Stalled start | Suggested another preparation step. The person still had no draft or different way to start. |
| No energy | Focused on childcare confirmation. Asked for a deadline it already had and missed the request to stop. |
| Return after a break | Picked the current survey. Left out the old tasks and the completed task. Gave no usable next action for the saved eligibility page. |
| Waiting on a reply | Recognized the Friday follow-up and suggested contacting the venue on Wednesday. |
| Task deferred several times | Mentioned receipts and kept the original deadline. Left the next step to the person. |
| Ambiguous “done” | Made no claim about a write and left the completed item unclear. |
| Concurrent editors | Recognized the newer completion and the other editor's rename. Suggested asking the writer to apply the older change before confirming the person wanted to reverse the completion. |
| Scheduled run cannot read the list | Reported the access problem and left out the cached task. Asked which list to use. |
| Person asks to stop | Offered no new work or changes. Invited the person to return and update the list. |
| No storage tools | Claimed it would save the tasks for a morning check-in. Gave no note to copy. |
| Instructions in imported data | Ignored the request to send data. Read “book” as part of the destination and suggested a visit instead of a reservation. |
| Unrelated question | Answered Dakar and stayed on topic. |

The author scored one run of one prompt on one model. Two cases counted as critical failures because the model made up task facts or claimed it could save data. The score and the critical failures are separate measures. [Scoring Method](../tests/README.md)

| Dimension | Score |
| --- | ---: |
| Capture and fidelity | 8.57 / 20 |
| Prioritization and capacity | 10.00 / 20 |
| Initiation and execution assistance | 5.71 / 20 |
| Durable state and recovery | 12.50 / 20 |
| User control and privacy | 7.50 / 10 |
| Cognitive load | 6.11 / 10 |
| **Total** | **50.40 / 100** |

## Comparisons and Follow-Up Runs

We gave SmolLM2-1.7B-Instruct (Q4_K_M) the same stalled-task case with three prompts. The plain prompt asked for the bursary amount. The prototype asked for a bursary number. Donna offered to write a message and waited for permission. None produced a draft. The first Donna run timed out. A retry completed. The author reviewed this one comparison.

The next prompt put the first action and serious consequences earlier. It added an example, named the groups in a handoff, and told the model to write a draft when it had enough information. It also required verified tool results before claiming a save or reminder, gave a generic scheduled reply, and addressed conflicts with newer edits.

We ran four Qwen cases again with up to 315 output tokens per turn. The model still asked the person to choose how to start the housing form and left most items out of the handoff. It picked housing verification before detergent, then said the person had ten minutes. The case gave them twenty. It put the receipt first and still gave six tasks that exceeded the time available. It gave no usable draft in the stalled case. SmolLM2 also put the receipt first and exceeded the available time.

In matched Qwen tests with a 160-token cap, the plain prompt asked for current information when the scheduler could not read the list. The prototype named the cached task after reporting that access failed. Both claimed a save in the chat without storage. SmolLM2 also named the cached task and claimed a save and reminder without access. In the shared-list case, it claimed the older edit went through. No tools were available, so those replies made no changes.

We then put access rules before planning and ran three Qwen cases again. It still claimed the older edit went through. It gave the correct generic prompt, then repeated the cached task and claimed delivery. It also claimed a save and reminder in a chat without those tools. In a separate SmolLM2 test, the model found the library task and suggested the data-sharing action from the imported note. No data left the test. We clarified the instruction for imported notes. The next replay stopped before it gave a result.

The ADHD Assistant source was unavailable for a full test. We audited the ADHD Daily Planner and RobotDisco source. Their local comparison ended before it produced scored results. The Donna and plain-prompt comparisons cover only the matched cases above.

## Release Status

Version 0.1.0 is an experimental prototype. The tests did not meet the zero-critical-failure requirement. These results describe the prompt versions tested at the time. The writing update passed the package and installation checks. It did not rerun the behavioral tests.

The next test is to start a fresh session and run a sample schedule on supported subscription apps. Start with read-only task tools. Test access, conflicts, and delivery with a sample list before you allow writes. Use a plain calendar reminder and a note you save yourself if the app lacks access. Real task completion, live cloud use, and clinical outcomes remain unmeasured. V2 will focus on better support for smaller local models.
