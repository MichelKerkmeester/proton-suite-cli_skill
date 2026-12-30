---
title: "Acceptance Criteria: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks"
description: "The criteria this packet must satisfy before it may be closed, each one met, waived by a decision record, or superseded by one."
trigger_phrases:
  - "proton suite foundation acceptance criteria"
importance_tier: "important"
contextType: "implementation"
_memory:
  continuity:
    packet_pointer: "system/001-proton-suite-foundation"
    last_updated_at: "2026-12-30T12:30:00Z"
    last_updated_by: "claude"
    recent_action: "Published the repository and read its settings back"
    next_safe_action: "None, the packet is complete"
    blockers: []
    key_files:
      - "SKILL.md"
      - "mode-registry.json"
      - "hub-router.json"
    completion_pct: 100
    open_questions: []
    answered_questions: []
---
<!-- SPECKIT_TEMPLATE_SOURCE: acceptance-criteria | v2.4 -->
# Acceptance Criteria: Proton Suite foundation: a parent hub with one mode per official Proton CLI, public repo base and spec tracks

> This document decides whether the packet may close. A packet is closeable when
> every row below is `Met`, `Waived` or `Superseded`.

---

<!-- ANCHOR:metadata -->
## 1. METADATA

**Packet:** system/001-proton-suite-foundation
**Level:** 2
**Status:** Complete
**Date:** 2026-12-30
<!-- /ANCHOR:metadata -->

---

<!-- ANCHOR:criteria -->
## 2. CRITERIA

| AC-ID | REQ | Given / When / Then | Verification | Status | Waiver | Verified-At |
|-------|-----|---------------------|--------------|--------|--------|-------------|
| AC-001 | REQ-001 | Given the finished hub, When `parent-skill-check.cjs` runs, Then it reports no failure | `all hard invariants passed, 0 warnings` for `mode-registry.json:1` | Met | - | - |
| AC-002 | REQ-002 | Given a packet, When its commands are compared with the program or source, Then none is unknown | Source review of all five packets, corrections in `implementation-summary.md:65` | Met | - | - |
| AC-003 | REQ-003 | Given the committed files, When `privacy-check.py --tree` and `--history` run, Then both exit 0 | `privacy-check.py --tree` and `--history` exit 0, locally and in CI (`scripts/privacy-check.py:1`) | Met | - | - |
| AC-004 | REQ-004 | Given a new folder in `specs/personal/`, When Git lists untracked files, Then it is not shown | `git check-ignore specs/personal/example/spec.md` prints the path, rule at `.gitignore:32` | Met | - | - |
| AC-005 | REQ-005 | Given the public repository, When its settings are read back, Then they match the sibling repositories and CI is green | First CI run on `main` succeeded, CodeQL reports 0 alerts and the settings read back equal to the sibling repositories (`.github/workflows/checks.yml:1`) | Met | - | - |
<!-- /ANCHOR:criteria -->

---

<!-- ANCHOR:closure -->
## 3. CLOSURE STATEMENT

**Closeable:** Yes

Every criterion is met.
<!-- /ANCHOR:closure -->
