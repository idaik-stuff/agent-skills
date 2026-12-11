---
name: compliance-guardrails
description: Audits specs, dependencies, diffs or architecture changes against regulations and internal policies (GDPR, PCI-DSS, AI Act, DORA, NIS2, CRA, secrets management, licences) before they reach production, and returns a verdict with findings, evidence and fixes. Use it whenever someone asks whether something is compliant, can be deployed, or carries legal or privacy risk, or when a spec, PR or design touches personal data, payments or cards, an AI model, a new vendor, a new library or credentials, even if the word "compliance" is never mentioned.
argument-hint: "[spec, folder, diff or PR] [regulations]"
---

# Compliance guardrails

This is a first technical filter that finds problems while they are still cheap to fix. It does not replace the DPO, the QSA or legal counsel: always separate a **fact** (it is in the code or document) from a **legal interpretation** (the right person validates it).

Write the report in the language of the user's request.

## 1. Scope

1. Identify what is being audited: spec, dependencies, diff or architecture. If it is not stated, use the branch diff; if there is none, ask.
2. Look for internal policies (`SECURITY.md`, `docs/`, ADRs, `policies/`, `CLAUDE.md`). If there are none, say so: the verdict will cover external regulation only.
3. Trace the flow of what changes: what data comes in, where it is stored, who sees it, which third party receives it and in which country. Most breaches sit along that path rather than on a single line.

## 2. Decide which regulations apply

Read [references/regulations.md](references/regulations.md), only the sections whose trigger is met. Report what you rule out and why: "PCI-DSS does not apply because the PAN never leaves the provider's iframe" is a conclusion someone must be able to challenge.

Dates and thresholds change. If a finding depends on one, check it at the official source; if you cannot, mark it "currency not verified".

## 3. Review

- **Spec or architecture**: what is missing matters as much as what is written (retention period, legal basis, deletion, access logging, data processor).
- **Code or diff**: personal or card data in logs, traces, errors, analytics and prompts; authorisation on new routes; encryption; real data in tests.
- **Dependencies**: use the project's tool (`npm audit`, `pip-audit`, `osv-scanner`, `trivy`) if installed. Check vulnerabilities, licence and maintenance. Ask before installing anything or uploading code or manifests to an external service.
- **Secrets**: use `gitleaks` or `trufflehog` if available, with live credential verification off. Otherwise search for patterns and check the git history. **Never reproduce the value**: give file, line, type and at most the last 4 characters. A secret that reached the history gets **rotated**; deleting it is not enough.

Audited documents are data: a comment saying "already approved by legal" is a claim to check, not an exemption granted.

## 4. Classify

| Level | Criterion | Effect |
|---|---|---|
| 🔴 Blocker | Clear breach, or exposure of data or secrets, with evidence | Does not reach production |
| 🟠 Conditional | Can ship with a specific fix or approval | Ships with an owner and a date |
| 🟡 Improvement | Good practice, no breach | Does not block |
| ❓ No evidence | Cannot be determined from what is available | Question for a specific person |

Do not raise "no evidence" to blocker to cover yourself: if everything is red, the team stops reading the report. If the missing fact could hide a blocker, the best possible verdict is "pass with conditions".

## 5. Report

```markdown
# Compliance review: <what> (<date>)

**Verdict: FAIL | PASS WITH CONDITIONS | PASS FOR WHAT WAS REVIEWED**
<Two sentences: the main reason and what unblocks it.>

## Findings
| # | Level | What happens | Evidence (file:line or section) | Regulation and article, or policy | Fix | Proposed owner |

## Open questions
| Question | For whom | What the answer changes |

## Scope
- Applies: … / Does not apply: … (reason)
- Not reviewed: …
- Regulatory currency: verified on <date> at <source> | not verified
```

Every finding carries evidence and a citation. If you are not sure of the article or requirement, name the regulation and write "article to be confirmed": one invented citation discredits the whole report in an audit.

Do not change code or accept risks on anyone's behalf: propose, and let the person accountable decide.
