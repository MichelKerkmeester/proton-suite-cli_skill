---
title: "Privacy and data protection"
description: "Explains what Proton can see when you use Proton Pass, what stays on your computer and what the tool reports."
trigger_phrases:
  - "privacy and data protection"
  - "proton pass privacy"
  - "proton pass telemetry"
  - "what can proton see"
version: 1.0.0.0
---

# Privacy and data protection

## 1. OVERVIEW

Explains what Proton can see when you use Proton Pass, what stays on your computer and what the tool reports.

---

## 2. HOW IT WORKS

A privacy question loads the privacy page of this packet. It tells apart what Proton promises in its policy and what the source code shows.

Proton cannot read what is in your vaults. The weak spot is your own computer, at the moment a secret is shown or written to a file. The page also lists the settings that stop the reports, the habits that keep your data safe and how to clean up.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/PRIVACY.md` | Reference | What Proton can see, what is stored and how to stay safe |
| `cli-proton-pass/ROUTER.md` | Router | Sends a privacy question to that page |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/privacy/what-proton-can-see.md` | Manual playbook | PASS-013 |
| `scripts/check-routing.py` | Automated test | Replays the prompt |

---

## 4. SOURCE METADATA

- Group: Privacy
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/privacy/privacy-and-data-protection.md`

Related references:

- [PASS-013](../../manual-testing-playbook/privacy/what-proton-can-see.md)
