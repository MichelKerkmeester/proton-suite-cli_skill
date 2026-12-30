---
title: "Feature Specification: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks"
description: "Proton publishes five command line tools and an agent has no safe, checked way to use them. This packet builds one public skill with a mode for each tool."
trigger_phrases:
  - "proton suite foundation"
  - "proton suite foundation a parent hub with one"
importance_tier: "normal"
contextType: "general"
---
<!-- SPECKIT_TEMPLATE_SOURCE: spec-core | v2.4 -->
# Feature Specification: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks

<!-- SPECKIT_LEVEL: 2 -->
---

<!-- ANCHOR:metadata -->
## 1. METADATA

| Field | Value |
|-------|-------|
| **Level** | 2 |
| **Priority** | P1 |
| **Status** | In Progress |
| **Created** | 2026-12-30 |
| **Branch** | `main` |
<!-- /ANCHOR:metadata -->

---

<!-- ANCHOR:problem -->
## 2. PROBLEM & PURPOSE

### Problem Statement
Proton publishes five command line tools, each with its own commands, sign-in and risks. The online documentation differs from the released programs in places, so an agent that follows it uses flags that do not exist and can expose a secret or delete data.

### Purpose
One public skill lets an agent use every official Proton CLI with commands checked at the source and a yes before anything changes.
<!-- /ANCHOR:problem -->

<!-- ANCHOR:measured-behavior -->
### Measured Behavior

```text
$ python3 -I scripts/check-structure.py
check-structure: 5 packets agree
```
<!-- /ANCHOR:measured-behavior -->

---

<!-- ANCHOR:scope -->
## 3. SCOPE

### In Scope
- Create a parent hub that routes a request to the packet of one Proton CLI.
- Create a packet for Pass, Drive, VPN, Mail Bridge and Mail Export.
- Create one shared safety reference for risk classes, secrets and approvals.
- Create a public system spec track and a private personal spec track.
- Publish the repository with a privacy check in the hooks and in CI.

### Out of Scope
- Community tools - they sign in to Proton with full account access.
- Products without an official CLI - there is nothing to run.
- Installing or signing in to a Proton tool - the operator does that.

### Files to Change

| File Path | Change Type | Description |
|-----------|-------------|-------------|
| `SKILL.md`, `ROUTER.md`, `mode-registry.json`, `hub-router.json` | Create | The hub and its routing |
| `cli-proton-*/` | Create | One packet per CLI |
| `shared/` | Create | Safety rules, product list and the install check |
| `scripts/`, `.githooks/`, `.github/` | Create | Privacy and structure checks |
| `specs/` | Create | The system and personal tracks |
<!-- /ANCHOR:scope -->

---

<!-- ANCHOR:requirements -->
## 4. REQUIREMENTS

### P0 - Blockers (MUST complete)

| ID | Requirement |
|----|-------------|
| REQ-001 | The parent skill check passes with one mode per official Proton CLI. |
| REQ-002 | Every documented command and flag exists in the released program or its source. |
| REQ-003 | No tracked file and no commit holds personal data. |

### P1 - Required (complete OR user-approved deferral)

| ID | Requirement |
|----|-------------|
| REQ-004 | Git ignores everything in the personal spec track except its README and placeholder files. |
| REQ-005 | The public repository has the settings of its sibling repositories and a green CI run. |

> Acceptance criteria for these requirements live in `acceptance-criteria.md`,
> which is the document that decides whether this packet may close.
<!-- /ANCHOR:requirements -->

---

<!-- ANCHOR:success-criteria -->
## 5. SUCCESS CRITERIA

- **SC-001**: `parent-skill-check.cjs` reports that all hard invariants passed.
- **SC-002**: `python3 -I scripts/privacy-check.py --history` exits 0.
- **SC-003**: The first CI run on `main` succeeds.
<!-- /ANCHOR:success-criteria -->

---

<!-- ANCHOR:risks -->
## 6. RISKS & DEPENDENCIES

| Type | Item | Impact | Mitigation |
|------|------|--------|------------|
| Dependency | Proton releases new CLI versions | Flags can change | Each packet names its checked version and tells the agent to read the installed help |
| Risk | A secret reaches the command line or a reply | High | Shared rules forbid it and the packets use prompts, `run` and `inject` |
| Risk | Personal data enters the public repository | High | The privacy check runs before a commit, before a push and in CI |
<!-- /ANCHOR:risks -->

---

<!-- ANCHOR:questions -->
## 10. OPEN QUESTIONS

None.
<!-- /ANCHOR:questions -->
