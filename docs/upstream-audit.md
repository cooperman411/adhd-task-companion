# Upstream Audit and Reuse

The audit used local copies at the commits below. It compared how the skills work. It did not measure ADHD outcomes.

## Donna ADHD Brain Dump

The repository has a skill, a README, and the MIT License. Its release listed one ZIP. The audited commit had no scripts, tests, test cases, or raw comparison transcripts. [Commit 652eba3](https://github.com/yuchenbigpen1/donna-skills/tree/652eba3b43a9187757538c3313e913032749c7a4) · [Skill](https://github.com/yuchenbigpen1/donna-skills/blob/652eba3b43a9187757538c3313e913032749c7a4/skills/adhd-brain-dump/SKILL.md) · [License](https://github.com/yuchenbigpen1/donna-skills/blob/652eba3b43a9187757538c3313e913032749c7a4/LICENSE)

The skill gives a first action and keeps a list during the conversation. It covers smaller steps, drafts, task completion, pauses, and handoffs. It reads a task list when the user gives permission. The README reports 4 wins, 1 loss, and 15 ties against a plain prompt across 20 scripted conversations. It also reports separate 56-case runs on two models. The author reported those results. The audit used its own test cases. [Donna README](https://github.com/yuchenbigpen1/donna-skills/blob/652eba3b43a9187757538c3313e913032749c7a4/README.md)

We adapted how Donna captures tasks and helps the person start. This skill adds verified changes to a task list, ways to resume, and scheduled check-ins. The install ZIP includes the original MIT notice. [Acknowledgments](../NOTICE.md) · [License](../LICENSE)

## RobotDisco ADHD Skills

The audited commit contains a Claude Code marketplace file, README, `CLAUDE.md`, source notes, 29 decision records, two plugins, reference files, and one Bash and jq script. The audit found no automated tests. The review checklist is part of the skill's instructions. [Commit 6aa869d](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e) · [Decision Records](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/adr) · [CC BY-SA 4.0 License](https://github.com/RobotDisco/adhd-skills/blob/6aa869dec63b421f6d638c0f24eeb6034a06e38e/LICENSE)

| Skill | What It Does |
| --- | --- |
| [gtd-triage](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/gtd/skills/gtd-triage) | Sorts an Org inbox into ready, waiting, someday, and Sunsama tasks. Gives the person changes to apply in Emacs. |
| [gtd-review](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/gtd/skills/gtd-review) | Checks deadlines first. Then checks routines, the reminder file, open work, and someday items. Uses Org states, Seafile, and rules for the owner's setup. |
| [brain-process-notes](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/brain/skills/brain-process-notes) | Reviews journal extracts and notes in Org-roam. Normally leaves file edits to the person. |
| [brain-session-journal](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/brain/skills/brain-session-journal) | Reads local Claude Code transcripts with a Bash and jq script. Appends approved journal entries and corrections to a set path. The helper passed a shell syntax check and a test with a fictional transcript. |
| [brain-weekly-review](https://github.com/RobotDisco/adhd-skills/tree/6aa869dec63b421f6d638c0f24eeb6034a06e38e/brain/skills/brain-weekly-review) | Picks an Org-roam note at random for review and guides a weekly reflection. Requires an existing notebook and the person's judgment. |

The decision records separate actual deadlines from planned work dates. They also separate capture from review and give waiting tasks their own status. Those ideas helped shape this skill. We wrote our own task instructions and templates. CC BY-SA requires attribution and ShareAlike for adaptations of protected material that you distribute.

## Other Projects Reviewed

The ADHD Assistant registry entry shows short plans and small steps. The repository returned 404 during the audit, so the full skill and license were unavailable for testing or reuse. The ADHD Daily Planner accounts for transitions and changes in energy. It uses a set multiplier for time estimates. This skill works with the person's estimates. The planner was a comparison source. [ADHD Assistant](https://www.skills.sh/ypyt1/all-skills/adhd-assistant) · [ADHD Daily Planner](https://github.com/curiositech/some_claude_skills/blob/main/.claude/skills/adhd-daily-planner/SKILL.md)
