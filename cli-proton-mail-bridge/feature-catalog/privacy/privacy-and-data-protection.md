---
title: "Privacy and data protection"
description: "Explains what your AI can see and do with your Proton Mail Bridge data, and how to limit that."
trigger_phrases:
  - "privacy and data protection"
  - "proton mail bridge privacy"
  - "proton mail bridge ai access"
  - "what can the ai see"
version: 1.0.0.0
---

# Privacy and data protection

## 1. OVERVIEW

Explains what your AI can see and do with your Proton Mail Bridge data, and how to limit that.

---

## 2. HOW IT WORKS

A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.

The page also lists what the tool itself can do and how to prevent misuse and leaks, with commands to block in an AI tool. It ends with a short note on what Proton itself sees.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/PRIVACY.md` | Reference | What the tool and your AI can do, and how to prevent leaks |
| `cli-proton-mail-bridge/ROUTER.md` | Router | Sends a privacy question to that page |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/privacy/what-your-ai-can-see.md` | Manual playbook | BRIDGE-013 |
| `scripts/check-routing.py` | Automated test | Replays the prompt |

---

## 4. SOURCE METADATA

- Group: Privacy
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/privacy/privacy-and-data-protection.md`

Related references:

- [BRIDGE-013](../../manual-testing-playbook/privacy/what-your-ai-can-see.md)
