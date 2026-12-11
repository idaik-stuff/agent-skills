---
name: pre-pr-audit
description: Audits the user's own git diff before opening a pull request, looking for side effects, duplicated logic, exposed secrets and missing test coverage, and writes the technical summary and test plan for the PR. Use it when the user is about to open a PR, asks whether their branch is ready, wants their changes checked before pushing, or needs a PR description.
argument-hint: "[base branch, default: the repository's main branch]"
---

# Pre-PR audit

The user wants to find the embarrassing thing before someone else does. Be the reviewer who read everything, and leave out what would not change the decision.

**It audits; it does not fix, commit, push or open the PR** unless asked.

## 1. See the whole change

```
git status --short
git fetch origin
git diff <base>...HEAD --stat
git diff <base>...HEAD
```

Base: the remote's main branch (`origin/HEAD`) unless stated. **Uncommitted and untracked files are not in that diff**: list them and ask whether they belong. If it is over about 400 lines or mixes topics, propose how to split it.

Work out the intent (branch, commits, spec) in one sentence. Everything that does not serve it is a candidate to be removed.

## 2. Audit

Read whole files around each hunk: side effects are almost never inside the diff.

| Look for | How |
|---|---|
| **Secrets** | `gitleaks` if installed; otherwise patterns, in **every commit of the branch**: deleting it in a later one does not help. Give file and line, never the value. If it was pushed, rotate it |
| **Side effects** | Who calls what changed? Signatures, defaults, return values, contracts, schema, configuration, shared state |
| **Correctness** | Errors swallowed, nulls, limits, concurrency, resources left open, permissions on new routes |
| **Duplication** | Search the repo for something that already does it, before judging |
| **Tests** | Does each new behaviour have a test that **would fail without the change**? A line executed is not a line checked |
| **Leftovers** | Debug output, commented-out code, TODOs, personal paths, accidental files, formatting noise |
| **Deployment** | Migrations, variables, order, way back. Documentation that is no longer true |

Run what the project has (tests, lint, types) and report the real result. If something could not be run, say so.

Try to **disprove** each finding before reporting it. No preferences of style that the linter does not enforce.

## 3. Result

```markdown
**Verdict: READY | FIX FIRST | SPLIT**
<one sentence>

| | Finding | Where | What fails, and when | Fix |
|---|---|---|---|---|
| 🔴 must fix · 🟡 worth it | | file:line | | |

**Checked:** <commands and result> · **Not checked:** …
```

With nothing found, say so plainly. Do not fill the table.

## 4. PR text

In the repository's language and template (`.github/pull_request_template.md`), if there is one:

```markdown
<Title: what changes, in the imperative, under 70 characters>

## Why
## What changes
<By behaviour, not file by file>
## How to review it
<Where to start; what deserves a careful look>
## Test plan
- [x] <what was really run, and its result>
- [ ] <what the reviewer should check, step by step>
## Risk and way back
```

Only tick what was run. Do not describe something in the PR as tested because it ought to be.
