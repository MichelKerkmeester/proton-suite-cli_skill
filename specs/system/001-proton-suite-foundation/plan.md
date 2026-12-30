---
title: "Implementation Plan: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks"
description: "Build the hub first, write each packet from the released program or its source, review every packet against that source, then publish."
trigger_phrases:
  - "proton suite foundation plan"
importance_tier: "normal"
contextType: "general"
---
<!-- SPECKIT_TEMPLATE_SOURCE: plan-core | v2.4 -->
# Implementation Plan: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks

<!-- SPECKIT_LEVEL: 2 -->

---

<!-- ANCHOR:summary -->
## 1. SUMMARY

### Technical Context

| Aspect | Value |
|--------|-------|
| **Language/Stack** | Markdown, JSON, Python 3.12, Bash |
| **Framework** | Skilled parent skill |
| **Storage** | None |
| **Testing** | Skilled skill checkers and two local Python checks |

### Overview
The hub routes by product name and holds no tool commands. Each packet carries the commands of one CLI. The skill checkers, a source review and the CI run prove the result.
<!-- /ANCHOR:summary -->

---

<!-- ANCHOR:quality-gates -->
## 2. QUALITY GATES

### Definition of Ready
- [x] Problem statement clear and scope documented
- [x] Success criteria measurable
- [x] Dependencies identified

### Definition of Done
- [x] All acceptance criteria met
- [x] `python3 -I scripts/check-structure.py` prints `5 packets agree`
- [x] Docs updated (spec/plan/tasks)
<!-- /ANCHOR:quality-gates -->

---

<!-- ANCHOR:architecture -->
## 3. ARCHITECTURE

### Pattern
Parent hub with packets

### Key Components
- **Hub**: picks the packet and holds no tool commands.
- **Packets**: one contract, router and reference set per CLI.
- **Shared safety reference**: one set of risk classes, so the packets cannot drift apart.
- **Privacy check**: stops personal data before it reaches a public commit.

### Data Flow
A request names a product. The hub selects the packet, the packet selects one reference and the agent runs or proposes the command.
<!-- /ANCHOR:architecture -->

---

<!-- ANCHOR:phases -->
## 4. IMPLEMENTATION PHASES

Follow the ordered tasks in `tasks.md`. It owns the Setup, Implementation and Verification phase checkboxes and task state.
<!-- /ANCHOR:phases -->

---

<!-- ANCHOR:testing -->
## 5. TESTING STRATEGY

| Test Type | Scope | Tools |
|-----------|-------|-------|
| Structure | Hub, packets, routes and links | `parent-skill-check.cjs`, `check-structure.py` |
| Source review | Every command, flag and risk class | Binary help and source code |
| Routing | Six playbook prompts | `manual-testing-playbook/` |
| Privacy | Files and commits | `privacy-check.py` |
<!-- /ANCHOR:testing -->

---

<!-- ANCHOR:dependencies -->
## 6. DEPENDENCIES

| Dependency | Type | Status | Impact if Blocked |
|------------|------|--------|-------------------|
| Proton releases and source code | External | Green | Commands cannot be checked |
| Skilled skill checkers | Internal | Green | The hub cannot be validated |
<!-- /ANCHOR:dependencies -->

---

<!-- ANCHOR:rollback -->
## 7. ROLLBACK PLAN

- **Trigger**: a published file holds personal data or a dangerous command.
- **Procedure**: make the repository private, fix the file and its history, then publish again.
<!-- /ANCHOR:rollback -->
