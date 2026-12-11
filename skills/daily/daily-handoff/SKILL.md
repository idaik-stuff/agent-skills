---
name: daily-handoff
description: Closes the user's working day with a short briefing covering progress made, open threads, current blockers and the first actionable step for tomorrow morning. Use it when the user says they are finishing for the day, asks to wrap up, what they did today or where they left off, or starts the morning asking what to begin with. For handing a long coding session to a new agent session, use session-handoff.
argument-hint: "[close | start]"
---

# Daily handoff

It is for a person who will arrive tomorrow without today's context in their head. If it takes more than a minute to read, it failed.

Write in the language of the user's request.

## Close the day

1. **Collect**, without asking what can be seen: today's conversation; in the repos touched, `git status`, `git log --since=midnight --author=<their email>`, branches not pushed and stashes; PRs with failing checks or waiting on them.
2. **Ask one thing**: "Anything in your head that isn't here?" If they do not answer, carry on.
3. **Write** `~/worklog/daily/<YYYY-MM-DD>.md` (append if it exists) and show it in chat.

```markdown
# <date>

**Tomorrow, first:** <one step that can be started without thinking: verb, file or link, and how to know it is done>

**Done**
- <result, not activity> (4 at most)

**Open**
- <thread> → next: <step>

**Blocked**
- <what> · waiting for <who/what> · since <date> · if it doesn't move: <alternative>

**Careful:** <unsaved or unpushed work, something left running, a hard date>
```

Leave out empty sections.

- **The first step is everything.** "Continue with the API" does not work. "Run `pytest tests/test_rules.py`; the activation test fails because of the timezone, look at `rules.py:88`" does. Pick **one**, about 15 minutes, with whatever it needs within reach.
- If a blocker is the priority, the first step is the message that unblocks it, drafted but not sent.
- **Done** means verified. If the tests were not run, it is "Open".
- A thread open for 3 days in a row: point it out, and propose doing it, splitting it or dropping it.
- Do not commit, push or close anything to tidy up; mention it under *Careful*.

If the day produced a clear achievement or decision, add one line offering `brag-doc-updater` or `decision-journal`.

## Start the day

Read the latest briefing and check what changed overnight (replies, checks, PRs). Answer in 5 lines at most: the first step, whether it still holds, and what is new. If the last one is several days old, say its date.
