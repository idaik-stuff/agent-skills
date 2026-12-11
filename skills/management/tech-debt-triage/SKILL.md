---
name: tech-debt-triage
description: Prioritises technical debt and refactoring by crossing high-churn areas of the repositories, recurring incidents and the blockers the team reports, ranked by real impact on speed and stability. Use it when someone asks what to refactor first, where the technical debt is, which parts of the code slow us down or keep breaking, how to justify time for debt to the business, or when planning a quarter with capacity for technical improvements.
argument-hint: "[repository(ies)] [period] [incidents] [retros or surveys]"
---

# Technical debt triage

Ugly code nobody touches costs nothing; mediocre code touched every week that takes production down costs a lot. Priority comes from **crossing three sources**, because each one alone misleads: churn also flags what is simply under development, incidents flag what has already been fixed, and complaints flag what annoys the loudest voice.

Write the report in the language of the user's request.

## 1. Gather the three sources

| Source | Where from | If missing |
|---|---|---|
| **Churn** | `scripts/hotspots.py` (below) | Essential; without a repository there is no triage |
| **Incidents** | Jira, PagerDuty, postmortems, CSV export | Use fix commits as an approximation, and say so |
| **Team pain** | Retros, surveys, 1:1s (anonymous), blocked tickets | Ask the user for the 3 blockers they hear most |

```
python <this skill's folder>/scripts/hotspots.py <repo> --since "6 months ago"
```

The script only reads git. It reports commits, lines changed, share of fixes, size and files that change together. Options: `--top`, `--json`, `--exclude <pattern>`, `--fix-regex`. Check that the repository is not a shallow clone and that the period reflects normal activity; a mass migration distorts it.

Judge the output: discard generated files, configuration and new features. Open the top 5–10 and confirm what the real problem is before calling it debt.

## 2. Group into themes

One row per problem that can be tackled, not per file: "fee calculation is spread across 4 services" rather than four files. Files that change together without sharing a folder often reveal hidden coupling.

Link each incident to a theme by evidence (file fixed, cause in the postmortem). If the link is an assumption, mark it.

## 3. Score

Each axis from 0 to 3, with the evidence beside it:

| Axis | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **Speed** | No drag | Annoyance | Often delays work | Blocks a priority this quarter |
| **Stability** | No incidents | 1 minor | Several, or 1 severe | Recurring with customer impact |
| **Exposure** | Will not be touched | Occasional | Every sprint | In the path of the next roadmap items |

`Impact = (Speed + Stability) × Exposure` (0–18). Effort: S (< 1 week), M (1–3), L (> 3); the team estimates it, and if you propose it, mark it "to be validated".

The score orders the conversation; it does not decide. If the order defies common sense, recheck the evidence and explain the exception. With one source behind it, confidence is **low**; with two, **medium**; with three, **high**.

## 4. Decide

- **Now**: high impact and a first step of ≤ 2 weeks.
- **In passing**: fixed when a story touches that area.
- **Plan**: high impact and L effort; split it and agree it with product.
- **Accept**: left on purpose, with the signal that would reopen it. This list saves repeating the same debate every quarter.

Do not propose full rewrites if a step-by-step path exists that delivers value at each step.

## 5. Report

```markdown
# Technical debt triage: <scope> (<period>)

**Recommendation:** <what to do first and what is gained, in business language>

| # | Theme | Speed | Stab. | Exp. | Impact | Effort | Confidence | Decision |

## 1. <Theme> (3 cards at most)
- **What it costs today:** <figures with their source>
- **Evidence:** churn … / incidents … / team …
- **First step (≤ 2 weeks):** …
- **How we will know it worked:** <metric, current value and review date>

## Debt we accept
| Theme | Why | What would reopen it |

## Limits
<missing sources, period, assumptions>
```

If there is no data for a figure (hours, euros), do not estimate it silently: give a range with the calculation visible, or say it is missing.

**At code and team level, never per person.** Do not list authors or use churn to judge anyone: if the team sees it as surveillance, they stop reporting problems.
