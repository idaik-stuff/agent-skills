---
name: brag-doc-updater
description: Updates the user's personal brag document each week by collecting their merged PRs, design documents, resolved incidents and key reviews, and turning them into concrete achievements with measurable impact. Use it when the user asks to update their brag doc, log or record their achievements, wonders what they accomplished this week or month, or wants to capture a win before forgetting it.
argument-hint: "[period, default: since the last entry] [a win to log]"
---

# Brag document updater

Achievements fade in weeks, and the numbers that prove them fade first. The job is to catch each one while it can still be checked, and to ask for the one thing Git does not know: why it mattered.

Write in the language of the existing document; if it is new, use the language of the request.

## Where

`~/worklog/brag/<YYYY>.md`, private and outside any repository. Create it on first use and say where it is.

## 1. Set the period

From the `Updated:` line in the file until today; with no file, the last 7 days. If the user came only to log one win, skip to step 3.

## 2. Collect (read-only)

| What | Where |
|---|---|
| Merged PRs | `gh search prs --author=@me --merged-at=">=<date>" --limit 100 --json title,url,repository,closedAt` |
| Reviews given | `gh search prs --reviewed-by=@me --updated=">=<date>" --limit 100 --json title,url,author` (drop their own) |
| Work without PRs | `git -C <repo> log --author=<their email> --since=<date> --oneline` in repos they name |
| Designs | Specs, ADRs and documents changed in those repos |
| Incidents, talks, help given | Ask: "Anything that left no trace? A fix under pressure, someone you helped, something you taught?" |
| Decisions | `~/worklog/decisions/` |

If a source fails, say so and continue. An empty list from a failed query is not "no achievements".

## 3. Turn activity into achievements

**Group first**: ten PRs for one feature are one achievement. A quiet week may have none; do not pad it.

Each entry answers: what was the problem, what did *they* do, what changed, how do we know?

- Weak: "Merged 6 PRs in the alerts module."
- Strong: "Alerts could repeat readings from before a rule existed. Redesigned activation so rules act only on new readings. Impact: [ask: how many false alerts before and after?]"

**Never invent impact.** Open the PR to understand it, and take figures only from what is written or what the user says. With no figure, use a verifiable effect ("removed a manual step from each release") or leave `[impact?]`. Ask at most 3 questions, about the most valuable entries.

Be exact about the role: led, contributed or supported. AI-assisted work counts; what the user specified, decided and verified is the achievement.

## 4. Write

Show the entries and write them after the user agrees. Skip those whose link is already there. Append; never reword past entries.

```markdown
# Brag document <YYYY>
Updated: <YYYY-MM-DD>

## <Month>
### <Achievement in one line, starting with a verb> · <date>
- **Problem:** …
- **What I did:** … (led | contributed | supported)
- **Impact:** <figure and source> | [impact?]
- **Evidence:** <links>
- **Shows:** <1–2 skills, e.g. technical leadership>
```

Close with one line: how many were added, and which `[impact?]` is most worth finding out this week. Keep out confidential company data the user could not take with them.
