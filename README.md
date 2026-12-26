# ADHD Task Companion

Bring a messy list or one task you’re stuck on. The assistant helps you choose what matters and take the first step. It can draft a reply, find a date in a form, or prepare a note you can use later. Give it permission to update your list if you want it to keep track for you.

## Use It From GitHub

Copy this prompt into your assistant or agent.

```text
Go to https://github.com/cooperman411/adhd-task-companion
Read SKILL.md and use it to help me with my tasks. Open the linked references as needed.
```

**Using Gemini?** [Download the ZIP](https://raw.githubusercontent.com/cooperman411/adhd-task-companion/main/downloads/adhd-task-companion-v0.1.0.zip) and unzip it. In Gemini, go to **Customize → Skills → Create → Upload**. Select the whole `adhd-task-companion` folder and select **Create**. The folder includes the instructions, references, and task template.

Then tell the assistant what’s on your mind.

> I need to renew my bus pass before Friday, call the dentist, and buy rice. I have ten minutes. Help me start.

You can type, dictate, or paste part of a list. You can use the skill with or without an ADHD diagnosis. The skill itself requires no account or new task app.

## Keep Using It

- **Use the list you already have.** Tell the assistant which list it can read and which changes it can make. Some apps require a paid plan or a connection to your task app.
- **Start a list.** Copy the [blank task list](assets/task-list.md) into a private note. If your assistant can edit files, give it access to that one note. In a chat without storage, ask for a note you can copy and save.
- **Set a morning check-in.** Test that the scheduled run can read the current list and deliver the reminder. Use a phone or calendar reminder if it cannot read the list. [Morning Check-Ins](references/morning-check-in.md)

Keep your task list and preferences in a private place you control. Try a sample list first and start with read-only access. In tests, small models sometimes claimed they saved a task or set a reminder when they had no access. One also suggested sharing information from an imported note. Check saves in your list and reminders in your scheduler. This skill helps with everyday organization. For ADHD diagnosis or treatment, speak with a qualified professional.

## Optional Install

Use the [v0.1.0 ZIP](https://raw.githubusercontent.com/cooperman411/adhd-task-companion/main/downloads/adhd-task-companion-v0.1.0.zip) if your app asks for an archive when you install a skill. For apps that load a skill folder, use a checkout of this repo or extract the ZIP. [Platform Setup](docs/platforms.md)

## Smaller Local Models

V2 will focus on making smaller local models more reliable, including in LM Studio. The priorities are shorter instructions, clearer task capture, and better replies when a model cannot save tasks or set reminders.

## Project Notes

- [Design and Evidence](docs/evidence.md)
- [Upstream Audit and Reuse](docs/upstream-audit.md)
- [Validation Report](docs/validation.md) and [Test Instructions](tests/README.md)
- [MIT License](LICENSE) and [Acknowledgments](NOTICE.md)

Use fictional examples in issues and pull requests. Keep your task list and identifying details private.
