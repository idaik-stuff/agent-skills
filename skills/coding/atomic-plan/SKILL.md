---
name: atomic-plan
description: Turns a spec or requirement into a sequence of small, verifiable tasks with acceptance criteria and edge cases before any code is touched, avoiding monolithic implementations that are hard to debug. Also known as spec-to-tasks. Use it when the user wants to plan an implementation, break down a feature, spec or ticket into steps or tasks, or is about to start something that spans several files.
argument-hint: "[spec, ticket or requirement]"
---

# Atomic plan

When a large change fails, anything could be the cause. When a small one fails, it is what you just touched. The plan buys that: each task leaves the system working and proves it.

**It ends with the plan.** Do not write code until the user agrees.

If the repository already has its own method (`AGENTS.md`, `CLAUDE.md`, `/sdd-plan` or similar), that one wins: use its format and levels, and take only the slicing criteria from here. If the change fits in one task, say so and skip the plan.

Write in the language of the user's request.

## 1. Understand

1. Read the spec and the code it will touch: where it goes, what pattern already exists, how it is tested. A plan made without opening the code invents files.
2. Write the **acceptance criteria** as observable behaviour: "given…, when…, then…".
3. Look for gaps: contradictions, undefined cases, what it does not say. Ask only what would **change the plan**; assume the rest, in writing.
4. State what is **out of scope**.

## 2. Slice

A task is atomic if:
- it has **one** reason to exist and fits in one commit, roughly under 200 lines;
- it can be **checked on its own**, with a command or a specific observation;
- afterwards everything **still works**, and it can be reverted without dragging others.

Slice **vertically**: a thin path that works end to end, then widen it. "All the models, then all the API, then all the UI" proves nothing until the end.

Order:
1. **The riskiest first.** If something could sink the plan (an unknown API, performance), start with a time-boxed spike whose output is an answer, not code.
2. Refactoring that makes room, **separate** from behaviour changes.
3. The minimum path, then edge cases, then the rest.
4. For data or contract changes: expand → migrate → contract, never all at once.

Each edge case belongs to a task, as a criterion. An "edge cases" task at the end is the one that gets cut.

## 3. Plan

```markdown
# Plan: <what>

**Goal:** <one sentence>
**Out of scope:** …
**Assumptions:** …

## Acceptance criteria
- AC1: given …, when …, then …

## Tasks
### T1 · <verb + result> · covers AC1
- **Touches:** <real files>
- **Done when:** <criterion, including its edge cases>
- **Check:** `<command>` → <expected result>
- **Depends on:** —

## Risks
| Risk | Signal | Plan B |

## Open questions
```

Before showing it: does every AC have a task, and every task an AC or an explicit reason? Is there one with "and" in its title? Split it. More than about 10 tasks: deliver only the first phase in detail.

While implementing later: one at a time, run its check, and if it disproves the plan, **stop and update it** rather than improvising.
