---
name: dependency-mapping
description: Analyses epics and roadmaps across several teams to identify critical blockers, cycles, technical coupling and points that need early alignment, with a visual map, critical path and list of conversations to have. Use it when preparing a PI planning, a quarter or a cross-team launch, when someone asks what depends on what, who blocks whom, what could delay a date or who to align with, or when several roadmaps or lists of epics are shared.
argument-hint: "[epics, roadmaps or Jira/Azure DevOps query]"
---

# Cross-team dependency map

The value lies in finding what **nobody has written down**: somebody already knows the dependencies linked in Jira; the ones that break dates are two teams changing the same contract without knowing it.

Write the report in the language of the user's request.

## 1. Gather

For each epic: id, name, team, estimated duration, target date and links. Files, pasted text or Jira, Azure DevOps or GitHub connectors all work, in read-only mode. If you only have part of the roadmap, say which teams are missing.

## 2. Find dependencies

| Type | What it is | Signals |
|---|---|---|
| `blocking` | B cannot start or finish without A | "Blocked by" links, "once the API from… is ready" |
| `coupling` | They touch the same thing: API, schema, event, library, environment | Same service or table in two epics; coordinated deployment |
| `alignment` | They share a decision: design, security, legal, data | Same domain or contradictory assumptions |

Also walk through **shared resources**: key people, platform, environments, deployment windows, vendors and approvals. They are often the bottleneck and appear in no epic. If code is accessible, compare contracts and imports.

Every dependency carries its evidence, and `confirmed: true` only if both sides have acknowledged it or it is documented. Those you deduced get `false`: they are questions, not facts.

## 3. Calculate

Write a JSON file and pass it to the script, which detects cycles, critical path, slack and concentration without arithmetic errors:

```json
{
  "epics": [
    {"id": "PAY-1", "name": "Charges API", "team": "Payments", "weeks": 6, "target": 8},
    {"id": "APP-4", "name": "New checkout", "team": "App", "weeks": 4, "target": 12}
  ],
  "dependencies": [
    {"from": "APP-4", "needs": "PAY-1", "type": "blocking", "confirmed": true, "evidence": "PAY-1, API section"}
  ]
}
```

```
python <this skill's folder>/scripts/depmap.py roadmap.json
```

`weeks` and `target` (the week it must be finished, counted from the start of the plan) are optional. Without durations there is no critical path: ask for them or say so, do not invent them. The calculation assumes each epic starts as soon as it can and **ignores capacity**: if a team runs several at once, reality will be worse; say so.

## 4. Interpret

Rank by **damage × urgency of the conversation**, not by number of arrows:

- **Cycle**: break it now, usually by agreeing a contract first or splitting an epic.
- **Critical path across teams**: every handover is a risk.
- **Epic that several others hang from**: can it ship in parts, or provide a mock?
- **Unconfirmed and on the critical path**: the first thing to ask about.

For each one, try to decouple before coordinating: contract first, mock, feature flag, backwards-compatible version, reordering or cutting scope. Coordination is the expensive option.

## 5. Report

```markdown
# Dependency map: <scope> (<date>)

**In short:** <the date most at risk, why, and what decision is needed this week>

## Critical blockers
| # | What | Teams | If it fails | Confirmed | How to decouple | Decide before |

## Conversations to have
| Who with whom | Exact question | Before | Who calls it |

## Map
<mermaid from the script>

## Other coupling and alignment
| What they share | Teams | Risk | Action |

## Assumptions and gaps
```

5 critical blockers at most. The map must be readable: beyond about 20 epics, draw only the critical path and whatever crosses teams.

Describe dependencies, not culprits ("APP-4 waits for PAY-1", not "Payments is delaying App"): every team will read the document.
