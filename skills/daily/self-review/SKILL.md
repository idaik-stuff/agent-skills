---
name: self-review
description: Writes the user's own self-review for a quarter or half-year by consolidating their brag document, delivery metrics, feedback received and lessons learned, and contrasting them with the rubric for their current or target level. Use it when the user has to write their self-assessment, prepare their own appraisal or promotion case, see how far they are from the next level, or look back on a period. It is about the user; to evaluate someone on their team, use perf-calibration.
argument-hint: "[period] [current or target level] [rubric]"
---

# Self-review

The reader is busy and did not see the work. A good self-review lets them repeat the argument in another room: few claims, each with proof, and an honest account of what did not go well, which is what makes the rest believable.

Write in the language of the user's request.

## 1. Gather

| Source | Where | If missing |
|---|---|---|
| Achievements | `~/worklog/brag/` | Run the collection in `brag-doc-updater` for the period |
| Decisions and lessons | `~/worklog/decisions/` | Ask for two: one that went well, one they would change |
| Goals | Agreed at the start of the period | Ask; without them, say what the work is being compared to |
| Feedback | Pasted by the user, verbatim | Say there is none; do not guess it |
| Rubric | Company ladder for the level | Propose one by scope, ambiguity and influence, marked provisional |

Without an employer, the review still works: use the user's own goals, and the rubric of the job they want.

## 2. Contrast with the rubric

For each criterion:

| Criterion | Evidence (2 at most) | Status | Gap |
|---|---|---|---|

Status: **sustained** (several times over the period), **once**, **no evidence**. No evidence does not mean they cannot do it; ask before calling it a gap. For the next level, only *sustained* supports the case: one brilliant project shows potential, not level.

Show this table **before** drafting and let the user correct it: it is where they remember what is missing.

## 3. Draft

```markdown
# Self-review · <period> · <level>

## In short
<3 sentences: the most important result, what it shows, what comes next>

## What I achieved
### <Result> (3–5 at most)
<Problem → what I did → impact, with link. Which goal or criterion it meets.>

## What did not go well
<1–2 real ones: what happened, my part in it, what I changed and whether it worked>

## Feedback I received and what I did with it
## Where I am against the level
## Next period
<2–3 goals with how they will be measured, and the support I need>
```

- **First person and active.** "I designed", not "it was designed". Credit others by what they did: it shows leadership and does not shrink the claim.
- **Say "I" and "we" accurately.** If the team did it, state the user's own part.
- **Delivery metrics are context, not merit.** Commits and PR counts say little, and less with AI; use lead time, stability or effect on users.
- **No false modesty and no inflation.** Flag both with the alternative: "helped a bit with" → "led the migration of"; "transformed" → what changed.
- **What did not go well is not a disguised strength** ("I'm a perfectionist"). Nor is it a confession: include what changed.
- Every figure needs a source; otherwise `[to confirm]`.

## 4. Test it

Finish with the **3 toughest questions** a manager or committee would ask, and the weakest claim in the text. Do not give a final rating; if the form requires a self-rating, show the evidence for the two plausible ones and let the user choose.

Save to `~/worklog/reviews/<period>.md`.
