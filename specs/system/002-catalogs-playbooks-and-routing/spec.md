---
title: "Feature Specification: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page"
description: "The hub and the five packets had one small playbook, no feature catalog and routers that matched fixed phrases only. This packet adds the missing documents and makes the routing testable."
trigger_phrases:
  - "proton suite catalogs and routing"
  - "proton suite feature catalogs"
importance_tier: "normal"
contextType: "general"
---
<!-- SPECKIT_TEMPLATE_SOURCE: spec-core | v2.4 -->
# Feature Specification: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page

<!-- SPECKIT_LEVEL: 2 -->
---

<!-- ANCHOR:metadata -->
## 1. METADATA

| Field | Value |
|-------|-------|
| **Level** | 2 |
| **Priority** | P1 |
| **Status** | Complete |
| **Created** | 2026-12-30 |
| **Branch** | `main` |
<!-- /ANCHOR:metadata -->

---

<!-- ANCHOR:problem -->
## 2. PROBLEM & PURPOSE

### Problem Statement
The skill had one small routing playbook and no feature catalog. The packet routers matched fixed phrases only, so an ordinary request often found nothing, and they loaded the pages of every weak match. No check tested a prompt against the routers.

### Purpose
A request in ordinary words reaches the right Proton tool and page, and a reader can look up and test everything each tool does.
<!-- /ANCHOR:problem -->

<!-- ANCHOR:measured-behavior -->
### Measured Behavior

```text
$ python3 -I scripts/check-routing.py
check-routing: 66 prompts route as expected
```
<!-- /ANCHOR:measured-behavior -->

---

<!-- ANCHOR:scope -->
## 3. SCOPE

### In Scope
- Create a feature catalog for the hub and for each of the five packets.
- Create a playbook for each packet and extend the hub playbook.
- Rewrite the five packet routers with one matching method, and give the hub router an active second stage.
- Add a check that replays every playbook prompt through the real routers.
- Bring all scripts, `AGENTS.md` and the README in line with the shared standards.

### Out of Scope
- New Proton commands - the references stay as they were checked in the foundation packet.
- Runs with a live agent or a signed-in account - the operator starts those.

### Files to Change

| File Path | Change Type | Description |
|-----------|-------------|-------------|
| `feature-catalog/`, `cli-proton-*/feature-catalog/` | Create | Six catalogs |
| `manual-testing-playbook/`, `cli-proton-*/manual-testing-playbook/` | Create or modify | Six playbooks |
| `ROUTER.md`, `hub-router.json`, `cli-proton-*/ROUTER.md` | Modify | Routing |
| `scripts/`, `.githooks/`, `shared/scripts/`, `.github/workflows/` | Modify | Routing check and code standard |
| `README.md`, `AGENTS.md` | Modify | Rewritten in the shared style |
<!-- /ANCHOR:scope -->

---

<!-- ANCHOR:requirements -->
## 4. REQUIREMENTS

### P0 - Blockers (MUST complete)

| ID | Requirement |
|----|-------------|
| REQ-001 | The hub and each packet have a feature catalog and a playbook that pass their package validators. |
| REQ-002 | Every playbook prompt reaches the expected mode, intent and pages through the real routers. |
| REQ-003 | Every command and flag in a catalog or playbook exists in the packet's references. |

### P1 - Required (complete OR user-approved deferral)

| ID | Requirement |
|----|-------------|
| REQ-004 | Every script passes ShellCheck or compiles and follows the code standard for headers, sections and type hints. |
| REQ-005 | No tracked file holds personal data. |

> Acceptance criteria for these requirements live in `acceptance-criteria.md`,
> which is the document that decides whether this packet may close.
<!-- /ANCHOR:requirements -->

---

<!-- ANCHOR:success-criteria -->
## 5. SUCCESS CRITERIA

- **SC-001**: `python3 -I scripts/check-routing.py` exits 0.
- **SC-002**: The catalog and playbook package validators report no violation for all six packages of each kind.
- **SC-003**: `parent-skill-check.cjs` reports that all hard invariants passed.
<!-- /ANCHOR:success-criteria -->

---

<!-- ANCHOR:risks -->
## 6. RISKS & DEPENDENCIES

| Type | Item | Impact | Mitigation |
|------|------|--------|------------|
| Risk | Keywords fit the test prompts only | Medium | Each round was scored on prompts written after the keywords, and the router falls back to choosing by meaning |
| Risk | A catalog names a command that does not exist | High | A script compares every command and flag with the references |
| Dependency | Proton releases a new CLI version | Catalogs can fall behind | The maintenance steps in `AGENTS.md` name the catalog and the playbook |
<!-- /ANCHOR:risks -->

---

<!-- ANCHOR:questions -->
## 10. OPEN QUESTIONS

None.
<!-- /ANCHOR:questions -->
