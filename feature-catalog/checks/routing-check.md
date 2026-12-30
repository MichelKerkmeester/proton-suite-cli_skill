---
title: "Routing Check"
description: "Replays every playbook prompt through the real routers."
trigger_phrases:
  - "routing check"
  - "routing check"
  - "replay prompts"
  - "test the router"
version: 1.0.0.0
---

# Routing Check

## 1. OVERVIEW

Replays every playbook prompt through the real routers.

---

## 2. HOW IT WORKS

`python3 -I scripts/check-routing.py` reads the prompts of all playbooks. It matches each one with the phrases in the hub `ROUTER.md` and then runs the router code in the packet's own `ROUTER.md`. It fails when the packet, the intent or the loaded pages differ from what the scenario expects.

The check proves the routing rules. Whether an agent follows them needs a run of the playbook.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `scripts/check-routing.py` | Script | The replay |
| `.github/workflows/checks.yml` | Workflow | Runs it on every push |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `scripts/check-routing.py` | Automated test | Replays the prompts |

---

## 4. SOURCE METADATA

- Group: Checks
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/checks/routing-check.md`
