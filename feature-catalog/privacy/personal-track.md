---
title: "Personal Track"
description: "Keeps notes about your own Proton account on your own machine."
trigger_phrases:
  - "personal track"
  - "personal proton notes"
  - "private spec folder"
  - "notes that stay on this machine"
version: 1.0.1.0
---

# Personal Track

## 1. OVERVIEW

Keeps notes about your own Proton account on your own machine.

---

## 2. HOW IT WORKS

`specs/personal/` holds plans and notes about one person's setup. Git ignores it, and the privacy check refuses a commit that adds a file there by force. Backups and downloads go to a folder the operator names, outside this repository.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `specs/personal/README.md` | Guide | What belongs there |
| `.gitignore` | Config | Keeps the folder out of git |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `scripts/check-structure.py` | Automated test | Files and links |

---

## 4. SOURCE METADATA

- Group: Privacy
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/privacy/personal-track.md`
