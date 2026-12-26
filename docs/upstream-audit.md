# Upstream audit and reuse

The audits used local checkouts pinned to the commits below. The comparison concerns the workflows, not ADHD outcomes.

## Donna ADHD Brain Dump

[Yuchen Zhang’s Donna skill, commit 652eba3](https://github.com/yuchenbigpen1/donna-skills/tree/652eba3b43a9187757538c3313e913032749c7a4). The tracked tree contains one complete [skill](https://github.com/yuchenbigpen1/donna-skills/blob/652eba3b43a9187757538c3313e913032749c7a4/skills/adhd-brain-dump/SKILL.md), [README](https://github.com/yuchenbigpen1/donna-skills/blob/652eba3b43a9187757538c3313e913032749c7a4/README.md), and [MIT license](https://github.com/yuchenbigpen1/donna-skills/blob/652eba3b43a9187757538c3313e913032749c7a4/LICENSE). The release listed a single ZIP asset. There are no tracked scripts, tests, evaluation fixtures, or raw comparison transcripts.

The instructions cover first response, maintaining a conversation-scoped list, choosing and resizing actions, drafting on request, completion, pausing, handoffs and authorized read-only task-source access. The README reports an earlier plain-prompt comparison over 20 scripted conversations, with 4 wins, 1 loss and 15 ties, and separate 56-case runs on two models. These are author-reported results without a tracked harness to reproduce them from the audited checkout. Our local tests use our own fixture inputs.

Adapted the capture and initiation pattern in the core and the interaction workflow, with the original MIT notice in the distributable archive. The portable task lifecycle extends that pattern with scoped persistence, verification, recovery, and scheduling. Donna’s conversational approach remains a useful baseline for people working through one item at a time. [Attribution](../NOTICE.md) · [License](../LICENSE)

## RobotDisco ADHD Skills

[RobotDisco’s repository, commit 6aa869d](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e). The tracked tree contains a Claude Code marketplace manifest, README, `CLAUDE.md`, source register, [29 decision records](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/adr), two plugin trees, reference files, one Bash/jq helper, and a [CC BY-SA 4.0 license](https://github.com/RobotDisco/adhd-skills/blob/6aa869dec63b421f6d638c0f24eeb6034a06e38e/LICENSE). No tracked test or CI suite was found. The review checklist is a runtime workflow.

| Skill | Behavior and coupling |
| --- | --- |
| [gtd-triage](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/gtd/skills/gtd-triage) | Routes an Org inbox using a decision hierarchy for ready work, waiting items, someday items and work routed to Sunsama. Presents an action summary for the user to apply in Emacs. |
| [gtd-review](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/gtd/skills/gtd-review) | Scans real deadline lead time first, then routines, tickler, active work and someday. Uses Org states, Seafile housekeeping and a completion gate tied to the user’s setup. |
| [brain-process-notes](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/brain/skills/brain-process-notes) | Reviews journal extracts and existing notes with a shared quality rubric. Intended for Org-roam, with file writes outside the ordinary flow. |
| [brain-session-journal](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/brain/skills/brain-session-journal) | Extracts local Claude Code transcripts with a Bash/jq script. Writes approved append-only journal entries and corrections in a specialized path. The helper passed shell syntax and a synthetic transcript check. |
| [brain-weekly-review](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/brain/skills/brain-weekly-review) | Combines a randomly selected Org-roam note review with weekly reflection. Requires user judgment and an existing notebook. |

The shared references describe Org conventions, timing rituals, state names, and note criteria. The decision history separates real deadlines from planned work, uses waiting state explicitly, and distinguishes capture from review. Those general concepts informed the original portable state and workflow. The Brain plugin, opinionated professional/personal routing, transcript collection, required rituals, and hard-coded application paths are outside this prototype’s scope. The CC BY-SA license requires attribution and ShareAlike for distributed adaptations of copyrighted expression. We distribute none of its text, scripts, or templates.

## Additional candidates from the research brief

The [ADHD Assistant registry entry](https://www.skills.sh/ypyt1/all-skills/adhd-assistant) shows short daily planning and microsteps. The source repository tree returned 404 during verification. The full skill and its license were therefore unavailable for reproducible comparison or reuse. [ADHD Daily Planner](https://github.com/curiositech/some_claude_skills/blob/main/.claude/skills/adhd-daily-planner/SKILL.md) provides explicit transition buffers and energy-aware pivots. Its prescribed estimation multiplier is different from this skill’s use of the person’s own estimates. It was reviewed as a comparator and no content from it is included in this repository. Broader product comparisons remain research leads.
