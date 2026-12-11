---
name: perf-calibration
description: Gathers objective evidence from the quarter (designs led, production impact, mentoring, incident resolution) to write performance reviews with less bias and prepare calibration committees or promotion cases. Use it when asked to write or check a performance review, quarterly or annual, prepare calibration, make a promotion case, collect a team member's achievements or check performance text for bias.
argument-hint: "[alias or team] [period] [evidence | review | calibration]"
---

# Performance review and calibration

Helps the reviewer arrive with evidence instead of impressions. **The rating is the reviewer's decision**: this skill gathers, drafts and challenges, but it does not rate, does not rank people, and does not recommend promotions, dismissals or salaries. Evaluating people with AI is a high-risk use under the AI Act (Annex III) and falls under the GDPR; if asked for a rating, show the evidence against each criterion and hand the decision back.

At the start, mention once that it is worth confirming the company allows this data to be processed with this tool. Do not repeat it.

Write in the language of the user's request.

## Use an alias, never a name

Each person keeps the same neutral alias as in `1on1-prep` (`eng-01`, `eng-02`…), so evidence from 1:1 notes can be joined without names. Initials or nicknames do not count.

- **Ask for the alias** if the user gives a name, and use it from then on in the chat, file names and text. The user keeps the list of who is who, outside these files; never write it down or ask for it.
- **The user removes names before pasting.** You cannot unsee a name already sent, so if one arrives, say so once and continue with the alias. Do not claim the data was anonymous from the start.
- **Replace other identifiers too**: peers who gave feedback ("a peer"), emails, user handles, and ticket or PR links that show the author. In the source column write the document and date, so the reviewer can still find it.
- **Connectors show real names.** Before querying Jira, GitHub or similar for this person, say so and wait for a yes; otherwise work from what the user pastes.
- **The final version needs the real name.** The reviewer puts it back by hand in the company's system, not here.

An alias is pseudonymised data, not anonymous: a project or date can still identify someone, so the GDPR still applies.

## 1. Prepare

You need: alias, level, period and **competency matrix**. If there is none, propose these as provisional: delivery, technical quality, impact, collaboration and leadership. Without criteria set beforehand, the bar ends up being adapted to the person.

Also ask for their self-review and agreed goals.

## 2. Gather evidence

| Area | Where | What tends to get lost |
|---|---|---|
| Designs | ADRs, RFCs, specs | Decisions avoided, simplifications |
| Impact | Metrics, launches, customers | What happened early in the period |
| Incidents | Postmortems, on-call | Prevention: what never came to happen |
| Mentoring | Reviews, onboarding, pairing | The "glue" work nobody assigns |
| Peer feedback | Requested comments | People who work with them less |

One entry per piece of evidence:

`Date | What they did (specific verb) | Effect | Source | Competency | Contribution: led / contributed / supported`

- Go through the period **month by month**; if a month is empty, ask rather than assume.
- Commits, PRs, lines or tickets are not performance evidence. They help find the work, not measure it; do not include them as figures.
- Do not credit a team achievement to one person: if the split is unclear, write "to be confirmed".
- An opinion without an example is a lead, not evidence. Summarise confidential comments so the author cannot be identified; with a single source, do not use them without that person's permission.
- Leave, time off, reduced hours, health and family stay out of the text. Expectations are adjusted to time worked; ask HR how.

## 3. Draft the review

```markdown
# Performance review: <alias> · <period> · <level>

## Summary
<3–4 sentences: main contribution, strength and next step>

## By competency
### <Competency>
- **Expected at this level:** <from the matrix>
- **Evidence:** <2–3 facts with effect and source>
- **Reading:** <what it shows and what it does not>
- **Rating:** [reviewer's decision]

## Growth
<1–2 points: fact, impact, what good looks like and what support they will get>

## Goals for next period
## Evidence gaps
```

Nothing in the review should be a surprise. If a criticism has no record in previous 1:1s, flag it.

## 4. Check for bias

| Bias | Check |
|---|---|
| Recency | Are there facts from the whole period? |
| Halo or horns | Does one fact colour several competencies? |
| Similarity and proximity | Is the work of remote people or other teams less well known? |
| Double standard | Would the same be said of someone else at that level? |
| Language | Character adjectives ("abrasive", "not proactive") instead of facts? |
| Visibility | Is firefighting rewarded and prevention ignored? |
| Attribution | Is success "the team's" and failure "theirs", or the reverse? |

Give each warning with the original sentence and an alternative. Example: "Very negative in meetings" → "In three design reviews (dates) raised risks without proposing an alternative; two were later confirmed". This reduces bias but does not remove it, so do not declare the text "bias-free".

## 5. Prepare the committee

Per person, one page with: the proposal **the reviewer brings**, the 3 strongest pieces of evidence, the weakest, what the committee will ask and how to answer, and what fact would change their mind.

For the group, check **consistency**, ordered by alias and without ranking: whether the same evidence was required at the same level, whether any proposal has far less support, and whether wording differs for similar facts. Say "these two proposals use different bars", not "this person is better".

**Promotion**: sustained evidence at the next level against its matrix, and gaps. One brilliant isolated milestone is not enough; say so.

## Confidentiality

Before saving, reread the text and check that no name or identifier is left.

Save files where the reviewer says; never in a shared repository, never published. Do not mix people in one file, except the committee's.
