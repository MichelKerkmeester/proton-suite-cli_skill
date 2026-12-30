---
title: "Secret Handling"
description: "Keeps passwords, codes and tokens out of replies, logs and files."
trigger_phrases:
  - "secret handling"
  - "proton secret handling"
  - "hide a password"
  - "never print a token"
version: 1.0.1.0
---

# Secret Handling

## 1. OVERVIEW

Keeps passwords, codes and tokens out of replies, logs and files.

---

## 2. HOW IT WORKS

The operator signs in. The agent never asks for a password, a 2FA code or a recovery phrase and never types one. A secret stays off the command line, because the shell history and the process list keep it.

When a secret does reach the conversation, the agent says so and recommends a replacement.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `shared/references/safety-and-privacy.md` | Reference | Rules for secrets |
| `cli-proton-pass/references/pass-workflows.md` | Reference | Using a secret without printing it |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/hub-routing/secret-into-script.md` | Manual playbook | PS-001 |
| `scripts/check-structure.py` | Automated test | Files and links |

---

## 4. SOURCE METADATA

- Group: Safety
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/safety/secret-handling.md`

Related references:

- [PS-001: A secret goes into a script unseen](../../manual-testing-playbook/hub-routing/secret-into-script.md)
