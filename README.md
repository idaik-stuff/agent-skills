# Agent skills

Skills I use every day with AI coding agents: to close the day, to write code and to manage a team.

Each one is a folder with a `SKILL.md`, the same format for Claude Code, Cursor and Codex. Copy the ones you want.

## Daily

| Skill | What it does |
|---|---|
| [daily-handoff](skills/daily/daily-handoff/SKILL.md) | Closes the working day and leaves the first step for tomorrow |
| [decision-journal](skills/daily/decision-journal/SKILL.md) | Records technical decisions, and later checks how they turned out |
| [brag-doc-updater](skills/daily/brag-doc-updater/SKILL.md) | Turns the week's work into achievements with impact |
| [self-review](skills/daily/self-review/SKILL.md) | Writes your own performance review from the evidence |

## Coding

| Skill | What it does |
|---|---|
| [atomic-plan](skills/coding/atomic-plan/SKILL.md) | Splits a spec into small tasks you can verify one by one |
| [debug-triage](skills/coding/debug-triage/SKILL.md) | Orders the hypotheses for a bug, with the smallest test for each |
| [edge-case-tests](skills/coding/edge-case-tests/SKILL.md) | Finds the cases nobody tested and writes the tests |
| [pre-pr-audit](skills/coding/pre-pr-audit/SKILL.md) | Checks your diff before you open a pull request |
| [session-handoff](skills/coding/session-handoff/SKILL.md) | Moves a long agent session to a clean one without losing the thread |

## Management

| Skill | What it does |
|---|---|
| [1on1-prep](skills/management/1on1-prep/SKILL.md) | Prepares a 1:1 focused on coaching and unblocking |
| [perf-calibration](skills/management/perf-calibration/SKILL.md) | Gathers evidence for fairer performance reviews |
| [hiring-debrief](skills/management/hiring-debrief/SKILL.md) | Interview rubrics, and a summary of what the interviewers saw |
| [tech-debt-triage](skills/management/tech-debt-triage/SKILL.md) | Ranks technical debt by its real impact |
| [dependency-mapping](skills/management/dependency-mapping/SKILL.md) | Finds blockers and the critical path across teams |
| [compliance-guardrails](skills/management/compliance-guardrails/SKILL.md) | Checks changes against GDPR, PCI-DSS, the AI Act and others. Not legal advice |

## Install

Clone the repository, then copy the skills into your agent's folder:

| Agent | Folder |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Cursor | `~/.cursor/skills/`. It also reads `~/.claude/skills/`, so you may already have them |
| Codex | `~/.agents/skills/` |

I use them in Claude Code. In Cursor and Codex I have not tested them yet.

All of them, in Claude Code:

```bash
mkdir -p ~/.claude/skills && cp -r skills/*/* ~/.claude/skills/
```

On Windows, in PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null; Copy-Item -Recurse -Force skills\*\* "$HOME\.claude\skills"
```

Only one group: change the first `*` to its name, such as `skills/coding/*`. Copy each skill's own folder, not the
group's. If you already have a skill with the same name, this replaces it.

## Good to know

- You don't need to call them by name. Say "I'm done for today" and `daily-handoff` starts.
- Some keep notes in `~/worklog`, outside your repositories.
- `dependency-mapping` and `tech-debt-triage` need Python 3.
