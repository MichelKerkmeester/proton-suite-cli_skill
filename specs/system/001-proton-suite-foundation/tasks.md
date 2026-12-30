---
title: "Tasks: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks"
description: "The ordered work for the hub, the five packets, the checks and the public repository."
trigger_phrases:
  - "proton suite foundation tasks"
importance_tier: "normal"
contextType: "general"
---
<!-- SPECKIT_TEMPLATE_SOURCE: tasks-core | v2.4 -->
# Tasks: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks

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

- [x] T001 Find every official Proton CLI (`shared/references/cli-landscape.md`). Verify: the file lists five tools with a source link.
- [x] T002 Create the two spec tracks and the ignore rules (`.gitignore`). Verify: `git check-ignore specs/personal/example/spec.md` prints the path.
- [x] T003 Add the privacy check and hooks (`scripts/privacy-check.py`). Verify: `python3 -I scripts/privacy-check.py --self-test` prints `self-test ok`.
<!-- /ANCHOR:phase-1 -->

---

<!-- ANCHOR:phase-2 -->
## Phase 2: Implementation

- [x] T004 Write the hub (`SKILL.md`, `ROUTER.md`, `mode-registry.json`, `hub-router.json`). Verify: `parent-skill-check.cjs` passes.
- [x] T005 [P] Write the five packets (`cli-proton-*/`). Verify: `package_skill.py --check --strict` passes for each.
- [x] T006 Review each packet against the released program or its source (`cli-proton-*/references/`). Verify: the corrections are listed in `implementation-summary.md`.
- [x] T007 Write the shared safety rules (`shared/references/safety-and-privacy.md`). Verify: `rg -n 'Access' shared/references/safety-and-privacy.md` prints the risk class.
<!-- /ANCHOR:phase-2 -->

---

<!-- ANCHOR:phase-3 -->
## Phase 3: Verification

- [x] T008 Run the hub, vocabulary, playbook, changelog and document checks. Verify: each exits 0.
- [x] T009 Replay the six routing prompts (`manual-testing-playbook/`). Verify: each prompt scores the expected mode.
- [x] T010 Publish the repository and read every setting back. Verify: the CI run on `main` succeeds.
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

- [x] CHK-010 [P0] Shell files parse [EVIDENCE: `bash -n` on the three shell files exits 0]
- [x] CHK-011 [P0] Hub and packets agree [EVIDENCE: `check-structure.py` prints `5 packets agree`]
<!-- /ANCHOR:code-quality -->

---

<!-- ANCHOR:testing -->
## Testing Checklist

- [x] CHK-020 [P0] All acceptance criteria met [EVIDENCE: `acceptance-criteria.md` section 2]
- [x] CHK-021 [P0] Routing prompts replayed [EVIDENCE: six of six score the expected outcome in `hub-router.json`]
<!-- /ANCHOR:testing -->

---

<!-- ANCHOR:security -->
## Security

- [x] CHK-030 [P0] No hardcoded secrets [EVIDENCE: `privacy-check.py` finds nothing]
- [x] CHK-031 [P0] No example puts a real secret on a command line [EVIDENCE: Pass examples read tokens with `read -rs`]
<!-- /ANCHOR:security -->

---

<!-- ANCHOR:docs -->
## Documentation

- [x] CHK-040 [P1] Spec, plan and tasks agree [EVIDENCE: all three name five packets]
- [x] CHK-042 [P2] README written [EVIDENCE: `README.md`]
<!-- /ANCHOR:docs -->

---

<!-- ANCHOR:file-org -->
## File Organization

- [x] CHK-050 [P1] Copied third-party sources stay in `scratch/` [EVIDENCE: `.gitignore` ignores `/specs/system/**/scratch/`]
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
