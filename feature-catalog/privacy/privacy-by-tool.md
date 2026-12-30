---
title: "Privacy By Tool"
description: "Explains what your AI can see and do with your Proton data in each tool, and how to limit that."
trigger_phrases:
  - "privacy by tool"
  - "proton ai privacy"
  - "what can the ai see"
  - "proton data protection"
version: 1.0.0.0
---

# Privacy By Tool

## 1. OVERVIEW

Explains what your AI can see and do with your Proton data in each tool, and how to limit that.

---

## 2. HOW IT WORKS

`PRIVACY.md` compares the five tools and links to the privacy page of each one. A question that names a product goes to the page of that product.

A general question gets its answer from the hub page. That page also says where the data goes and what really stops an AI.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `PRIVACY.md` | Reference | What the tool and your AI can do, and how to prevent leaks |
| `ROUTER.md` | Router | Sends a privacy question to that page |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/privacy/what-your-ai-can-see.md` | Manual playbook | PS-012 |
| `scripts/check-routing.py` | Automated test | Replays the prompt |

---

## 4. SOURCE METADATA

- Group: Privacy
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/privacy/privacy-by-tool.md`

Related references:

- [PS-012](../../manual-testing-playbook/privacy/what-your-ai-can-see.md)
