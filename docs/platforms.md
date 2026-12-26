# Platform Setup

Start with the [repository prompt](../README.md#use-it-from-github) if your assistant can read GitHub. This works with cloud and local apps that can open the repo. If your app asks for a ZIP to install a skill, use the [optional download](../README.md#optional-install).

We checked the linked provider guides on December 26, 2026. Access can depend on your app, plan, and account settings. Check the [Validation Report](validation.md) for what we tested.

## Start With the Access You Have

- **Chat without repo access.** Paste [SKILL.md](../SKILL.md). Keep a private note. Paste the current part of the list when you return. Set a reminder on your phone or calendar if you want one.
- **Files or projects.** Add the skill instructions and choose one list. An uploaded file is a copy. Start a fresh chat and check that it can see the latest edit.
- **Scheduled runs.** Try the [morning check-in prompt](../references/morning-check-in.md) with a sample list and read-only access. Use a plain reminder if the scheduled run cannot read the current list.
- **Connected tools.** Give access only to the list and actions you approve. Check read and write permissions separately. Keep private details out of notifications.

For a folder install, use a checkout of the repo or unzip the package. Put the folder named `adhd-task-companion` in the location listed for your app. Keep `SKILL.md`, `references/`, and `assets/` together.

## ChatGPT, Codex, and Claude

| Platform | Install or Use | List Access and Scheduling |
| --- | --- | --- |
| ChatGPT | In an eligible workspace, open Plugin Directory → Skills → Add → Upload from your computer. You can also paste the instructions into a private Project or chat. | Projects can keep instructions, files, and chats. Tasks created in a Project cannot read files stored or uploaded there. Use a plain reminder or test an approved connector in the scheduled run. Enable push or email in notification settings. [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Scheduled Tasks](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) |
| Codex | Put the folder in `.agents/skills/` in a private workspace or repository. For your own account, use `~/.agents/skills/`. Invoke `$adhd-task-companion`. | Use a private file that the session can read. Use Scheduled in ChatGPT desktop or web where available. For a desktop run that needs a local file, leave the computer on and the app running. Check access again in cloud, worktree, and read-only sessions. Use the plain reminder if the scheduled run cannot read the list. [Skills](https://learn.chatgpt.com/docs/build-skills) · [Scheduling](https://learn.chatgpt.com/docs/automations?surface=app) |
| Claude | In a supported account, enable code execution and upload the ZIP in Customize → Skills. You can also paste the instructions into a Claude Project. | Treat a private Project attachment as a copy until you verify write access. Use Cowork or the newer Claude experience for recurring tasks where available. Check that the remote run can reach the approved list. It may have different access from your local Project folder. [Skills](https://support.claude.com/en/articles/12512176-what-are-skills) · [Projects](https://support.claude.com/en/articles/9517075-what-are-projects) · [Cowork Schedules](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork) · [Cowork Projects](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork) |
| Claude Code | Put the folder in `.claude/skills/` for a project or `~/.claude/skills/` for your account. Invoke `/adhd-task-companion`. | Use a private file in the permitted workspace. Cloud schedules such as `/schedule` select the repository and connectors separately. Check file access and how long the session runs before using desktop or local schedules. [Skills](https://code.claude.com/docs/en/skills.md) · [Cloud Scheduled Tasks](https://code.claude.com/docs/en/routines.md) |
| Claude Duet | We could not confirm a first-party setup under this name. Paste the core instructions into a chat. If your app calls the feature Cowork, use the Claude row above. | Keep a private note and use a phone reminder until you verify storage or scheduling in your app. [Claude Cowork](https://claude.com/product/cowork) |

## Gemini, Mistral Vibe, and Lumo

| Platform | Install or Use | List Access and Scheduling |
| --- | --- | --- |
| Gemini Apps | In a supported app, open Customize → Skills and upload the folder. You can also paste the core instructions into a Gem. | Gemini documents files in task threads and separate schedules for task mode and chat. Keep Activity and account settings affect Drive and Calendar access. Check which mode your schedule uses. Then check whether it can read the latest list. [Skills](https://support.google.com/gemini/answer/17094296?hl=en) · [Gems](https://support.google.com/gemini/answer/15235603?hl=en) · [Tasks](https://support.google.com/gemini/answer/17094710?hl=en) · [Task Schedules](https://support.google.com/gemini/answer/17094507?hl=en) · [Chat Schedules](https://support.google.com/gemini/answer/16316416?hl=en) |
| Gemini CLI | For a workspace, use `.gemini/skills/` or `.agents/skills/`. For your account, use `~/.gemini/skills/`. | Use a private file the command-line app can read. Gemini Apps schedules cannot use files that are local to the command-line app. Use a device reminder or a separate scheduler you trust. [Gemini CLI Skills](https://geminicli.com/docs/cli/skills/) |
| Mistral Vibe | In Work, use Skills to add the skill. In the Vibe Code command-line app, use `.vibe/skills/` or `.agents/skills/` in a trusted workspace. You can also set a custom path. | Work scheduled tasks are in public preview and have plan limits. Test with an approved Work project, library, or connector. Check whether the schedule reads the latest list. In the command-line app, use a private local file or paste the prompt. [Vibe Naming](https://help.mistral.ai/en/articles/682992-le-chat-is-now-vibe) · [Work Skills](https://docs.mistral.ai/vibe/work/web/skills) · [Work Scheduled Tasks](https://docs.mistral.ai/vibe/work/web/scheduled-tasks) · [Vibe Code Skills](https://docs.mistral.ai/vibe/code/cli/skills) |
| Lumo | Open Customize → Skills → Add → Upload a skill. Lumo documents ZIP and Markdown support. | Use a private Project or a Proton Drive link with limited access. Lumo documents scheduled tasks for its macOS, Windows, and Linux desktop apps. Use Run now to check access, the list version, and delivery. [Skills](https://proton.me/support/lumo-skills) · [Projects](https://proton.me/support/lumo-projects) · [Schedules](https://proton.me/support/lumo-schedules) |

### Gemini Apps Upload

1. Download the [skill ZIP](https://raw.githubusercontent.com/cooperman411/adhd-task-companion/main/downloads/adhd-task-companion-v0.1.0.zip).
2. Extract it on your computer. Open Gemini and go to **Customize → Skills → Create → Upload**.
3. Select the extracted `adhd-task-companion` folder. It contains `SKILL.md` at the top level, with `references/` and `assets/` beside it.
4. Review the upload and select **Create**. If the folder upload is unavailable or rejected, select `SKILL.md` and add the Markdown files from `references/` and `assets/` before you create the skill.

For one chat, you can paste the text from [SKILL.md](../SKILL.md). Paste or attach a reference when you need it. The extra files are instructions and a blank task list. Access to Drive, Calendar, and other tools depends on the connected apps and permissions in Gemini. Check access in the scheduled run itself before you rely on it. [Gemini Skill Upload Instructions](https://support.google.com/gemini/answer/17094296?hl=en)

## Other Assistants and Local Models

| Platform | Install or Use | List Access and Scheduling |
| --- | --- | --- |
| Dot by New Computer | The vendor announced that access would end October 5, 2025. If you kept an export, use it in a supported assistant. | Paste the prompt in another assistant and use a calendar reminder. [New Computer Announcement](https://new.computer/) |
| Muse / Allume | Allume, formerly Muse, documents Model Context Protocol (MCP) access. Keep your task list there if you want. Paste the skill into your assistant and check access before you use an approved connection. | The Allume product page did not establish support for native Agent Skills or scheduling. Use a copy of the current list and a plain reminder. For another product called Muse, use the prompt until you can check its features. [Allume](https://allume.com/) |
| Grok | Paste the core instructions into Grok chat. In Grok Bot, you can save a private skill. Check which reference files it accepts. Grok Build Terminal UI reads skills in `.grok/skills/`. | Grok Bot supports cloud routines. Check the bot, time zone, list, and destination. Use Test to check delivery. For Grok Build, check what the workspace can read. [Grok](https://grok.com/product/grok) · [Grok Bot Skills and Routines](https://docs.grok.com/grok-bot/skills-routines-and-automations) · [Grok Build Skills](https://docs.grok.com/build/features/skills-plugins-marketplaces) |
| OpenClaw | Put the skill in `<workspace>/skills/`. Check the skill settings and access for the agent you use. | Give the agent access to one private list. Cron can run a selected session and send the result to an approved channel. Check the run account, current list, gateway, time zone, and recipient. Give the run read-only access. [Skills](https://docs.openclaw.ai/tools/skills) · [Cron Jobs](https://docs.openclaw.ai/automation/cron-jobs) · [Memory](https://docs.openclaw.ai/concepts/memory-architecture) |
| LM Studio | Paste the core instructions into the system prompt. Save them as a preset and select it in a fresh chat with your chosen model. | Keep a private note and paste the current part of the list. A preset only stores model settings and instructions. If you use MCP, give a trusted file or task tool limited access. Test the model and tool permissions first. [Presets](https://lmstudio.ai/docs/app/presets) · [MCP](https://lmstudio.ai/docs/app/mcp) |
| Other local tools | OpenCode documents `.opencode/skills/` and compatible paths. In an Ollama or llama.cpp chat client, paste the core as a system prompt. Use [Agent Skills](https://agentskills.io/specification) if the app can load them. | A file tool or connector gives the model file access. Use a device reminder or a local scheduler on a computer that stays awake. Check file access and delivery under the account that runs the schedule. [OpenCode](https://opencode.ai/docs/skills/) · [Ollama Tool Calling](https://docs.ollama.com/capabilities/tool-calling) |

## Test Your Task App

1. Check if your assistant has a connection for the app, such as Todoist, TickTick, Microsoft To Do, or a private document. Check which operations are read-only and which can change a task.
2. Choose one list. Add a sample task and make a change in the app. Start a new chat and check that the assistant can read the change. If you plan to give write access, ask the assistant to complete that sample task. In the original app, verify that it changed the correct task ID once.
3. For a scheduled run, repeat the read test from the scheduler. Check that you receive the result. Try a missing or inaccessible sample list. The reply should ask you to open or share the list and omit tasks from older copies.
4. For a shared list, have one agent read a sample task. Have the writer complete it and edit an unrelated task. Ask the first agent to apply an older change. Check that the newer edits survive and the conflict is reported. If the provider supports revision checks, confirm it rejects the older revision. [Task List and Updates](../references/task-source.md)
5. If you have read-only access or no connection, paste the current part of the list. Ask for an update you can copy. Keep your existing app as the place you track tasks.
