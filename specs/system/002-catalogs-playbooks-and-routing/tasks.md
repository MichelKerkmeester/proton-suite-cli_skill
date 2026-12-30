---
title: "Tasks: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page"
description: "The ordered work for the catalogs, the playbooks, the routers, the scripts and the two entry documents."
trigger_phrases:
  - "proton suite catalogs and routing tasks"
importance_tier: "normal"
contextType: "general"
---
<!-- SPECKIT_TEMPLATE_SOURCE: tasks-core | v2.4 -->
# Tasks: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page

<!-- SPECKIT_LEVEL: 2 -->

---

<!-- ANCHOR:notation -->
## Task Notation

| Prefix | Meaning |
|--------|---------|
| `[ ]` | Pending |
| `[x]` | Completed |
| `[P]` | Parallelizable |
| `[B]` | Blocked |

**Task Format**: `T### [P?] Description (file path). Verify: <command> prints <expected output>`
<!-- /ANCHOR:notation -->

---

<!-- ANCHOR:phase-1 -->
## Phase 1: Setup

- [x] T001 Compare the hub and packets with the current skill, catalog and playbook contracts. Verify: the gaps are listed in `spec.md` section 2.
- [x] T002 Add the routing check (`scripts/check-routing.py`). Verify: it fails on a wrong route and exits 0 on a right one.
<!-- /ANCHOR:phase-1 -->

---

<!-- ANCHOR:phase-2 -->
## Phase 2: Implementation

- [x] T003 [P] Write a catalog and a playbook for each packet (`cli-proton-*/`). Verify: both package validators pass.
- [x] T004 Write the hub catalog and extend the hub playbook (`feature-catalog/`, `manual-testing-playbook/`). Verify: both package validators pass.
- [x] T005 Rewrite the packet routers and activate the hub's second stage (`ROUTER.md`, `cli-proton-*/ROUTER.md`). Verify: `python3 -I scripts/check-routing.py` exits 0.
- [x] T006 Bring the scripts to the code standard (`scripts/`, `.githooks/`, `shared/scripts/`). Verify: ShellCheck exits 0.
- [x] T007 Rewrite the README and `AGENTS.md`. Verify: `validate_document.py` passes for both.
<!-- /ANCHOR:phase-2 -->

---

<!-- ANCHOR:phase-3 -->
## Phase 3: Verification

- [x] T008 Compare every command and flag in the new files with the references. Verify: no unknown command is reported.
- [x] T009 Score the routers on prompts written after the keywords. Verify: the scores are in `implementation-summary.md`.
- [x] T010 Run the skill, vocabulary, catalog, playbook, changelog and privacy checks. Verify: each exits 0.
<!-- /ANCHOR:phase-3 -->

---

<!-- ANCHOR:completion -->
## Completion Criteria

- [x] All tasks marked `[x]`
- [x] No `[B]` blocked tasks remaining
- [x] Manual verification passed
<!-- /ANCHOR:completion -->

---

<!-- ANCHOR:cross-refs -->
## Cross-References

- **Specification**: See `spec.md`
- **Plan**: See `plan.md`
<!-- /ANCHOR:cross-refs -->

---

## Verification Checklist

<!-- ANCHOR:protocol -->
## Verification Protocol

| Priority | Handling | Completion Impact |
|----------|----------|-------------------|
| **[P0]** | HARD BLOCKER | Cannot claim done until complete |
| **[P1]** | Required | Must complete OR get user approval |
| **[P2]** | Optional | Can defer with documented reason |
<!-- /ANCHOR:protocol -->

---

<!-- ANCHOR:pre-impl -->
## Pre-Implementation

- [x] CHK-001 [P0] Requirements documented in spec.md [EVIDENCE: `spec.md` section 4]
- [x] CHK-002 [P0] Technical approach defined in plan.md [EVIDENCE: `plan.md` section 3]
<!-- /ANCHOR:pre-impl -->

---

<!-- ANCHOR:code-quality -->
## Code Quality

- [x] CHK-010 [P0] Shell files are clean [EVIDENCE: `shellcheck` on `scripts/`, `shared/scripts/` and `.githooks/` exits 0]
- [x] CHK-011 [P0] Hub and packets agree [EVIDENCE: `check-structure.py` prints `5 packets agree`]
<!-- /ANCHOR:code-quality -->

---

<!-- ANCHOR:testing -->
## Testing Checklist

- [x] CHK-020 [P0] All acceptance criteria met [EVIDENCE: `acceptance-criteria.md` section 2]
- [x] CHK-021 [P0] Routing prompts replayed [EVIDENCE: `check-routing.py` prints `66 prompts route as expected`]
<!-- /ANCHOR:testing -->

---

<!-- ANCHOR:security -->
## Security

- [x] CHK-030 [P0] No hardcoded secrets [EVIDENCE: `privacy-check.py` finds nothing]
- [x] CHK-031 [P0] No scenario needs an account or runs a change [EVIDENCE: every scenario stops at the proposed command]
<!-- /ANCHOR:security -->

---

<!-- ANCHOR:docs -->
## Documentation

- [x] CHK-040 [P1] Spec, plan and tasks agree [EVIDENCE: all three name six catalogs and six playbooks]
- [x] CHK-042 [P2] README rewritten [EVIDENCE: `README.md`]
<!-- /ANCHOR:docs -->

---

<!-- ANCHOR:file-org -->
## File Organization

- [x] CHK-050 [P1] Work files stay in `scratch/` [EVIDENCE: `.gitignore` ignores `/specs/system/**/scratch/`]
<!-- /ANCHOR:file-org -->

---

<!-- ANCHOR:summary -->
## Verification Summary

| Category | Total | Verified |
|----------|-------|----------|
| P0 Items | 8 | 8/8 |
| P1 Items | 2 | 2/2 |
| P2 Items | 1 | 1/1 |

**Verification Date**: 2026-12-30
<!-- /ANCHOR:summary -->
