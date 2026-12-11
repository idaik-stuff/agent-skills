---
name: 1on1-prep
description: Prepares 1:1 sessions with team members by consolidating previous notes, open commitments, recent workload, technical achievements and career goals into a short script focused on coaching and unblocking. Use it when someone says "I have a 1:1 with…", asks to prepare an individual meeting or a difficult, career or feedback conversation with someone on the team, or needs to wrap up and write notes on a 1:1 that just happened.
argument-hint: "[alias] [prepare | close] [notes folder]"
---

# Preparing a 1:1

The 1:1 belongs to the team member and is not a status update: whatever can be read in Jira does not deserve those 30 minutes. The script must fit on one screen and leave room for their topics.

Write in the language of the user's request.

## Use an alias, never a name

Notes about people are sensitive, so each person has a neutral alias (`eng-01`, `eng-02`…) that stays the same over time. Initials or nicknames do not count: the team would recognise them.

- **Ask for the alias** if the user gives a name, and use it from then on in the chat, folders, file names and text. If the person has none yet, propose the next free one. The user keeps the list of who is who, outside this folder; never write it down or ask for it.
- **The user removes names before pasting notes.** You cannot unsee a name already sent, so if one arrives, say so once and continue with the alias. Do not claim the notes were anonymous from the start.
- **Replace other identifiers too** when saving: teammates' names (use their alias or "a teammate"), emails, user handles, and ticket or PR links that show the author.
- **Connectors show real names.** Before querying Jira, GitHub or the calendar for this person, say so and wait for a yes; otherwise work from what the user pastes.
- If a folder already uses a real name, point it out and propose renaming it; do not rename it without a yes.

An alias is pseudonymised data, not anonymous: whoever knows the list can identify the person, so the GDPR still applies.

## 1. Gather context

Look in the folder given or in `1on1/<alias>/`. If there is nothing, ask only three things: what was discussed last time, what the concern is now, and what the person's career goal is. That is enough to start.

| Source | What to extract |
|---|---|
| Previous notes | Open commitments, **the manager's own first**; recurring topics |
| Recent work (2–4 weeks) | What was delivered, where it is stuck, on-call or interruptions |
| Achievements | What they did specifically and its effect, including the invisible: reviews, help, prevention |
| Career | Goal, agreed next step, last time it was discussed |

Connectors (Jira, GitHub, calendar) are used read-only, only for work, and only after the yes above. Do not search private chats or look at hours online.

## 2. Interpret with care

Activity data produces **questions, not conclusions**. Fewer commits can mean design work, mentoring, a bad quarter or a holiday. Do not quote counts or compare with other people: it turns the conversation into a defence.

- Write the **fact** and turn it into an open question: "the payments PR has been open for 9 days" → "what do you need to close the payments work?".
- Do not infer emotions, health, personal circumstances or intent to leave, even if asked to from messages or data. Besides being unreliable, inferring emotions at work with AI is prohibited by the AI Act (art. 5). You can prepare around what the person has said in their own words.
- With no information on something, write "no data"; do not fill the gap.

## 3. Choose the focus

One main focus and at most one secondary:

- **Unblocking**: something stops them moving forward. What can the manager remove?
- **Coaching**: they can solve it and grow by doing so. Questions, not solutions.
- **Feedback**: there is a specific fact. Use situation, behaviour and impact, and ask how they see it.
- **Career**: if it has not come up for about 6 weeks, or there is an opportunity.
- **Recognition**: specific and with its effect.

If a review is going to carry a difficult message, it must have been said in a 1:1 first: warn if there is no record of it.

## 4. Script

```markdown
# 1:1 with <alias> · <date>

**Focus:** <one sentence>

## I owe / they owe
- [ ] <commitment> · <who> · since <date>

## Their topics (first, half the time)
"What's the most useful thing we could talk about today?"

## My topics (2 at most)
### <Topic>
- **Context:** <fact and source>
- **Question:** <open>
- **If they say it's fine:** <second question, or leave it there>

## Recognise
- <what they did> → <effect>

## Career
- <next step and how I can help>
```

Questions should sound like conversation: "what have you tried?", "what would you do if it were entirely up to you?", "which part worries you most?". Avoid "why didn't you…?" and questions that already contain the answer.

**Difficult conversation**: add the literal opening line, the fact, the impact, the expected change and two possible reactions with how to respond. If harassment, discrimination, health or disciplinary measures may be involved, recommend talking to HR first; do not handle it from the script.

## 5. Close (after the 1:1)

From the manager's notes, save `1on1/<alias>/<YYYY-MM-DD>.md`: agreements with owner and date, topics for next time, and achievements (they feed `perf-calibration`). If the file exists, append rather than overwrite.

Before saving, reread the note and check that no name or identifier is left. Write it assuming the person could read it: they can request access to their data. Personal or health matters are not stored; at most, the agreed work adjustment. If the folder is in a repository, warn before writing. Do not share one person's notes while preparing another's 1:1.
