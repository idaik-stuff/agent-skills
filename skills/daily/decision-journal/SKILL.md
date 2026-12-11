---
name: decision-journal
description: Records the user's relevant technical or architecture decisions with their context, discarded alternatives and expected outcome, and later reviews them against what really happened in production so the user can judge their own judgement. Use it when the user has just chosen between options, says "I've decided to…", asks to note down a decision, or wants to review past decisions or see how good their predictions were.
argument-hint: "[log <decision> | review]"
---

# Decision journal

Memory rewrites what we expected once we know the result. This journal freezes the prediction beforehand, so that later the user can tell a **good decision** from **good luck**.

It is private. An ADR explains a decision to the team; this records the user's reasoning and doubts. If the decision also deserves an ADR, say so.

Write in the language of the user's request.

## Where

`~/worklog/decisions/<YYYY-MM-DD>-<slug>.md`

## Mode A: log

Worth logging if it is hard to reverse, costly, or there was real doubt. If it is trivial, say so and do not create an entry.

Take what you can from the conversation and the code; ask only what is missing, **3 questions at most**. The most valuable: *"What do you expect to happen, by when, and how sure are you?"*

```markdown
---
date: <YYYY-MM-DD>
status: open
review: <YYYY-MM-DD>
confidence: <%>
---

# <The decision, in one sentence>

**Context:** <what was known then, the constraint that weighed most, what was unknown>

| Option | For | Against | Why not |
|---|---|---|---|
| **<chosen>** | | | — |
| <discarded, including "do nothing"> | | | |

**Deciding reason:** <one>
**I expect:** <observable result, with a figure if possible, and by when>
**I'd know I was wrong if:** <early signal>
**How reversible:** easy | costly | no way back
**How I was:** <optional: rushed, tired, under pressure>
```

- Do not make the options look worse to flatter the chosen one. If an alternative seems better, say so **once**, before logging.
- "It will go well" is not a prediction. Push for something checkable: "p95 under 300 ms in January".
- The confidence is the user's; do not fill it in.
- Review date: when the result will be visible, usually 1–3 months.

## Mode B: review

1. List the open ones whose date has passed, and choose with the user (3 at most per session).
2. Show **what they expected before** what happened.
3. Gather evidence: metrics, incidents, code, later PRs. With none, ask; do not assume success.
4. **Append** the section below. Never edit what was written originally: if it can be corrected, it is worthless.

```markdown
## Review · <date>
**What happened:** <with evidence>
**Prediction:** met | partly | missed | still unknown
**Was it a good decision with what I knew?** yes | no, because …
**What I did not see, and whether I could have:** …
**Next time:** <one rule, or "nothing to change">
```

Cross both: good decision with a bad result = bad luck or a real unknown, do not change the method; bad decision with a good result = **the most dangerous**, because it teaches the wrong thing.

## Patterns

From 8 reviewed decisions on, look for them: does 80 % confidence come true about 80 % of the time? Which kinds fail? Do rushed ones fail more? Give the counts ("3 of 5") and the size of the sample; with fewer, say it is too early.
