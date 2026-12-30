---
title: "Structure Check"
description: "Checks that the hub, the packets, the catalogs, the playbooks and the links agree."
trigger_phrases:
  - "structure check"
  - "structure check"
  - "dead links"
  - "hub and packets agree"
version: 1.0.0.0
---

# Structure Check

## 1. OVERVIEW

Checks that the hub, the packets, the catalogs, the playbooks and the links agree.

---

## 2. HOW IT WORKS

`python3 -I scripts/check-structure.py` compares the hub files with the packets on disk. It fails when a route names a missing file, a reference has no route, a catalog or playbook does not list one of its files or a link leads nowhere.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `scripts/check-structure.py` | Script | The comparison |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `scripts/check-structure.py` | Automated test | Files and links |

---

## 4. SOURCE METADATA

- Group: Checks
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/checks/structure-check.md`
