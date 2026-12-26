# ADHD Task Companion

Turn what’s on your mind into one action you can take now. Your assistant can help with the work itself, such as drafting a reply, finding a starting point in a form, or preparing a handoff. It can keep your list current when it has access and you’ve asked it to.

## Try it now

Open [SKILL.md](SKILL.md) and copy its text into a ChatGPT, Claude, Gemini, or other AI chat or project instructions. Then say something like:

> I need to renew my bus pass before Friday, call the dentist, and buy rice. I have ten minutes. Help me start.

You can also say “I’m stuck on this,” “I finished the form,” or “Help me pick up where I left off.” Share a small piece of a list, dictate fragments, or start with one task. You don’t need an ADHD diagnosis, an account for this skill, or a new task app.

## Keep using it

- **Use your own list.** Tell the assistant which list to use and what it may read or update. A paid plan or connector might be required by your assistant.
- **Start a list.** Copy the [blank task list](assets/task-list.md) into a private note. If your assistant can maintain the note, give it access to that one file. In a chat without storage, say “Give me a short restart note I can save.”
- **Get a morning check-in.** Follow the [check-in guide](references/morning-check-in.md) for your assistant, calendar, or phone. Test that it can reach your current list and deliver the reminder.
- **Install as a skill.** Download the [skill ZIP](https://raw.githubusercontent.com/cooperman411/adhd-task-companion/main/downloads/adhd-task-companion-v0.1.0.zip), or use the folder method in the [platform guide](docs/platforms.md). The same instructions work as an ordinary prompt.

Keep task data and personal preferences in a private place you control, separate from the skill. This experimental release is best tried with a sample list first. The local model tests show that a model can claim a save or reminder it could not make, or suggest sharing information from an imported note. Start with read-only access and verify outcomes in your own list or scheduler. Check what your assistant can actually read, update, remember, or schedule. Using the skill grants no access by itself. This is practical organizational support. Speak with a qualified professional for ADHD diagnosis or treatment.

**Smaller local models.** V2 will focus on making smaller local models more reliable, including in LM Studio. Priorities are shorter instructions, clearer task capture, and better handling when the model cannot save tasks or schedule reminders.

## Verify or contribute

- [Design and evidence](docs/evidence.md)
- [Upstream audit and reuse](docs/upstream-audit.md)
- [Validation report](docs/validation.md) and [how to rerun the tests](tests/README.md)
- [MIT license](LICENSE) and [attribution](NOTICE.md)

Use fictional examples in issues and pull requests. Please keep task lists and identifying details private.
