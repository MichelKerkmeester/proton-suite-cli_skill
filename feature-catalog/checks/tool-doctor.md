---
title: "Tool Doctor"
description: "Shows which Proton command line tools are installed."
trigger_phrases:
  - "tool doctor"
  - "proton doctor"
  - "is pass-cli installed"
  - "which proton tools do i have"
version: 1.0.0.0
---

# Tool Doctor

## 1. OVERVIEW

Shows which Proton command line tools are installed.

---

## 2. HOW IT WORKS

`bash shared/scripts/doctor.sh` prints one line per tool. It never signs in, opens a keychain or contacts an account. It shows a version for Proton Pass only, because asking the other tools can start more than a version check.

Exit code 0 means that at least one tool was found, and 1 means none.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `shared/scripts/doctor.sh` | Script | Finds the tools |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `scripts/check-structure.py` | Automated test | Files and links |

---

## 4. SOURCE METADATA

- Group: Checks
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/checks/tool-doctor.md`
