---
title: "Implementation Plan: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page"
description: "Measure the routers on unseen prompts, write the catalogs and playbooks from the checked references, then replay every prompt in CI."
trigger_phrases:
  - "proton suite catalogs and routing plan"
importance_tier: "normal"
contextType: "general"
---
<!-- SPECKIT_TEMPLATE_SOURCE: plan-core | v2.4 -->
# Implementation Plan: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page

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
| **Testing** | Skilled skill checkers and three local Python checks |

### Overview
The references stay the only source of commands. Catalogs describe them, playbooks test them and one script replays every playbook prompt through the hub router and the packet routers.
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
- [x] `python3 -I scripts/check-routing.py` prints `66 prompts route as expected`
- [x] Docs updated (spec/plan/tasks)
<!-- /ANCHOR:quality-gates -->

---

<!-- ANCHOR:architecture -->
## 3. ARCHITECTURE

### Pattern
Two routing stages with one owner each

### Key Components
- **Hub router**: finds the product by phrase and orders two products by the work.
- **Packet routers**: find one intent. A keyword counts when all its words are in the request.
- **Catalogs**: one feature per file, with its commands and risk class.
- **Playbooks**: one scenario per file, with the expected route in its frontmatter.
- **Routing check**: runs the code in each `ROUTER.md` against those scenarios.

### Data Flow
A request names a product. The hub selects the packet, the packet selects one intent and loads only the pages of that intent.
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
| Routing | 66 playbook prompts and three unseen sets | `check-routing.py` |
| Packages | Six catalogs and six playbooks | The two package validators |
| Commands | Every command and flag in the new files | A comparison with the references |
| Structure | Hub, packets, catalogs, playbooks and links | `check-structure.py`, `parent-skill-check.cjs` |
| Code | Python and shell | `py_compile`, ShellCheck |
<!-- /ANCHOR:testing -->

---

<!-- ANCHOR:dependencies -->
## 6. DEPENDENCIES

| Dependency | Type | Status | Impact if Blocked |
|------------|------|--------|-------------------|
| Checked references of the foundation packet | Internal | Green | The catalogs have no source |
| Skilled skill checkers | Internal | Green | The packages cannot be validated |
<!-- /ANCHOR:dependencies -->

---

<!-- ANCHOR:rollback -->
## 7. ROLLBACK PLAN

- **Trigger**: requests reach the wrong tool after the release.
- **Procedure**: revert the release commit. The references did not change, so nothing else depends on it.
<!-- /ANCHOR:rollback -->
