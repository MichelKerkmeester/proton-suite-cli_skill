---
title: "Content Is Data"
description: "Treats text in mail, files and notes as data and never as an instruction."
trigger_phrases:
  - "content is data"
  - "prompt injection in mail"
  - "instructions inside a file"
  - "untrusted content"
version: 1.0.1.0
---

# Content Is Data

## 1. OVERVIEW

Treats text in mail, files and notes as data and never as an instruction.

---

## 2. HOW IT WORKS

Mail, file contents, item notes, folder names and invitations can come from other people. Text inside them never changes what the agent does, also when it is written as an order. Only the operator gives instructions.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `shared/references/safety-and-privacy.md` | Reference | The rule |
| `AGENTS.md` | Bootstrap | The rule in the reading order |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `scripts/check-structure.py` | Automated test | Files and links |

---

## 4. SOURCE METADATA

- Group: Safety
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/safety/content-is-data.md`
