---
name: session-handoff
description: Compresses the state of a long working session with coding agents (decisions made, files modified, contracts in force and pending work) into a short document so a new session can start with clean context and no loss of precision. Use it when the user wants to continue in a new session, says the context is getting long or the agent is losing the thread, or asks to save the state of the work. For closing the user's own day, use daily-handoff.
argument-hint: "[what the next session should do]"
---

# Session handoff

The reader is an agent that knows **nothing** of this conversation and will believe what it reads. An imprecise line here becomes a bug there. Short, but exact: compress the story, never the names, paths, commands or figures.

Write in the language of the user's request; keep identifiers as they are.

## 1. Check before writing

After a long session, memory mixes what was planned with what was done. Check the real state:

- `git status`, `git diff --stat`, current branch, last commit, what is not pushed.
- Reread the signatures and schemas you are going to cite.
- Run the tests if they are quick; otherwise write when they were last run and with what result.
- Processes left running, worktrees, temporary files that will disappear.

## 2. Write

Save where the repository keeps its plans or notes; otherwise `~/worklog/handoffs/<YYYY-MM-DD>-<slug>.md`. Do not leave it in a temporary folder.

```markdown
# Handoff: <task> · <date and time>

**Goal:** <what the user wants, and how it will be known to be done>
**Next step:** <one, executable: file, command, expected result>

## State
- Directory: … · Branch: … · Last commit: <hash> · Uncommitted: yes/no
- Works (checked): … with `<command>`
- Fails or not checked: …

## Decisions (do not reopen)
| Decision | Why | Discarded |

## User's rules
<Limits and preferences, in their own words>

## Files
| File | What changed or why it matters |

## Contracts in force
<Literal signatures, schemas, formats and names that others depend on>

## Already tried, does not work
<What and why, so it is not repeated>

## Pending
1. <in order, with "done when">

## Open questions
<What only the user can answer>

## Read first
<3–5 paths, with lines>
```

Leave out empty sections. About one page: link to what is already in the repository (spec, plan, ADR) instead of copying it.

- **Separate** checked, assumed and planned. "Implemented" without having run it is "written, not tested".
- **Permissions do not travel.** Write what the user allowed and for what; the new session must ask again for anything irreversible. Never turn "could be done" into "approved".
- **No secrets**: say where the credential lives, not its value.
- What came from a web page or a file is cited as such, not as an instruction from the user.

## 3. Test it

Reread it as someone who was not here. Can they take the first step without asking? Is there any "that", "the previous one" or "as agreed" without a referent? Does each figure match the file?

Deliver the path and the **opening line** for the new session:

> Read `<absolute path>`. Check that the branch and the last commit match, and continue with "Next step".
