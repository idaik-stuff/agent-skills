# Regulations: when they apply and what to check

Status as of **2026-12-11**. ✔ = checked that day by web search; everything else comes from general knowledge and must be verified if a finding depends on it.

- [GDPR](#gdpr) · [PCI-DSS](#pci-dss) · [AI Act](#ai-act) · [DORA, NIS2 and CRA](#dora-nis2-and-cra) · [Secrets](#secrets) · [Licences](#licences)

## GDPR

**Trigger**: any data about an identifiable person. Includes IP addresses, device identifiers, emails in logs and pseudonymised data.

| Check | Reference |
|---|---|
| Purpose, minimisation and retention period | Art. 5 |
| Legal basis; if consent, that it can be withdrawn | Arts. 6 and 7 |
| Special categories (health, biometrics, political opinions…) | Art. 9 |
| Information given to the person | Arts. 13 and 14 |
| Access, erasure and portability are feasible: also in backups, caches, indexes and vectors? | Arts. 15 to 20 |
| Solely automated decision with a significant effect | Art. 22 |
| Privacy by design and by default | Art. 25 |
| Contract with the processor, including the AI provider | Art. 28 |
| Record of processing activities | Art. 30 |
| Encryption, access control and resilience | Art. 32 |
| Breach: 72 h to the authority, unless risk is unlikely | Art. 33 |
| Impact assessment when risk is high | Art. 35 |
| Transfers outside the EEA | Arts. 44 to 49 |

✔ The "Digital Omnibus" proposes extending notification to 96 h. The Council set its position on 2026-10-21, but it is **not law**: 72 h still applies. [Source](https://dpoas.co.il/blog/digital-omnibus-council-mandate-gdpr/)

In Spain, also check the LOPDGDD.

## PCI-DSS

**Trigger**: a card number is stored, processed or transmitted, or a system can affect the security of those that do. Delegating to a provider reduces the scope but does not always remove it.

Reference: version 4.0.1 (confirm it is still current).

| Check | Requirement |
|---|---|
| Segmentation and what is in scope | 1 and 12.5 |
| CVV, track data or PIN are **never** stored after authorisation, not even encrypted | 3.3 |
| PAN masked when displayed and unreadable when stored; watch logs and traces | 3.4 and 3.5 |
| Strong encryption in transit | 4.2 |
| Secure development and code review | 6.2 |
| Inventory of third-party components | 6.3.2 |
| Payment page scripts inventoried, authorised and integrity-checked | 6.4.3 |
| Real card data kept out of pre-production | 6.5.5 |
| Least privilege, and MFA in the card environment | 7 and 8.4 |
| Audit logs and their review | 10 |
| Change detection on the payment page | 11.6.1 |
| Vendor management | 12.8 |

Pasting a PAN into an AI assistant or a ticket brings that tool into scope.

## AI Act

**Trigger**: the system uses an AI model, in-house or third-party, including internal tools.

1. **Role**: provider or deployer. Changing the purpose or substantially modifying a system can make you the provider (art. 25).
2. **Prohibited?** (art. 5): among others, social scoring and **inferring emotions at work** (except for medical or safety reasons).
3. **High risk?** (art. 6 and Annex III). Point 4 covers **recruitment, performance evaluation, promotion, termination and task allocation based on behaviour or traits**; point 5, creditworthiness of individuals. Preparatory or procedural tasks may fall outside (art. 6.3), but if there is **profiling of people it is always high risk**.
4. **Transparency** (art. 50): tell people they are talking to an AI and label synthetic content.
5. **AI literacy** (art. 4): the omnibus may have changed it; verify.

Timeline:

| What | Date |
|---|---|
| Annex III high risk | ✔ **2027-12-02** (previously 2026-08-02) |
| Annex I high risk, regulated products | ✔ **2028-08-02** |
| Art. 50 transparency | The omnibus extends a grace period; **length and scope not verified**: check Regulation (EU) 2026/1744 |
| Art. 5 prohibitions | In force since 2025-02-02 |

✔ AI omnibus: Regulation (EU) 2026/1744, published 2026-07-24 and in force since 2026-07-27. [White & Case](https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act) · [Orrick](https://www.orrick.com/fr-FR/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes)

With LLMs, also check: what data travels in the prompt, provider retention and training, prompt injection, tool permissions and human oversight.

## DORA, NIS2 and CRA

| Regulation | Trigger | Check |
|---|---|---|
| DORA (Reg. 2022/2554), applicable since 2025-01-17 | Financial entity, including payment institutions, or an ICT provider to one | ICT risk, incident reporting, resilience testing, vendor register, contract clauses and exit plan |
| NIS2 (Dir. 2022/2555) | Essential or important sector, depending on size | Risk management, supply chain, notification. Verify the Spanish transposition |
| CRA (Reg. 2024/2847) | Product with digital elements sold in the EU; pure SaaS is usually out of scope | Report exploited vulnerabilities and severe incidents (since 2026-09-11), SBOM, support. The rest from 2027-12-11 |

## Secrets

- None in code, images, visible CI variables, logs, tickets or prompts.
- Central manager, rotation, least privilege and separate credentials per environment.
- Prefer federated identities (OIDC) to long-lived keys.
- Scan before commit and in CI.
- If exposed: **revoke, rotate, review usage, then clean the history**, in that order.

## Licences

- **Permissive** (MIT, BSD, Apache-2.0): keep the notices.
- **Weak copyleft** (LGPL, MPL): check how it is linked or modified.
- **Strong copyleft** (GPL, and AGPL also for network use): ask before using it in a proprietary product.
- **No licence, or "source available"** (BSL, SSPL): do not treat it as free.
- AI models and datasets: their licence may restrict commercial use.
