---
title: "Privacy By Tool"
description: "Explains how Proton protects data in each tool and what an AI agent changes about that."
trigger_phrases:
  - "privacy by tool"
  - "proton privacy"
  - "what can proton see"
  - "proton data protection"
version: 1.0.0.0
---

# Privacy By Tool

## 1. OVERVIEW

Explains how Proton protects data in each tool and what an AI agent changes about that.

---

## 2. HOW IT WORKS

`PRIVACY.md` compares the five tools and links to the privacy page of each one. A question that names a product goes to the page of that product.

A general question gets its answer from the hub page. That page also says that text your agent reads goes to the company behind the AI, where the protection of Proton no longer applies.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `PRIVACY.md` | Reference | What Proton can see, what is stored and how to stay safe |
| `ROUTER.md` | Router | Sends a privacy question to that page |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/privacy/what-proton-can-see.md` | Manual playbook | PS-012 |
| `scripts/check-routing.py` | Automated test | Replays the prompt |

---

## 4. SOURCE METADATA

- Group: Privacy
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/privacy/privacy-by-tool.md`

Related references:

- [PS-012](../../manual-testing-playbook/privacy/what-proton-can-see.md)
