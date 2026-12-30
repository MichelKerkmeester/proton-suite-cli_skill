---
title: "Acceptance Criteria: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page"
description: "The criteria this packet must satisfy before it may be closed, each one met, waived by a decision record, or superseded by one."
trigger_phrases:
  - "proton suite catalogs and routing acceptance criteria"
importance_tier: "important"
contextType: "implementation"
_memory:
  continuity:
    packet_pointer: "system/002-catalogs-playbooks-and-routing"
    last_updated_at: "2026-12-30T13:00:00Z"
    last_updated_by: "claude"
    recent_action: "Wrote the catalogs, the playbooks and the new routers, and all checks pass"
    next_safe_action: "Run the playbooks with a live agent when the operator wants a behaviour test"
    blockers: []
    key_files:
      - "ROUTER.md"
      - "hub-router.json"
      - "scripts/check-routing.py"
    completion_pct: 100
    open_questions: []
    answered_questions: []
---
<!-- SPECKIT_TEMPLATE_SOURCE: acceptance-criteria | v2.4 -->
# Acceptance Criteria: Proton Suite catalogs, playbooks and routing: a feature catalog and a playbook for the hub and every packet, and routers that find the right page

> This document decides whether the packet may close. A packet is closeable when
> every row below is `Met`, `Waived` or `Superseded`.

---

<!-- ANCHOR:metadata -->
## 1. METADATA

**Packet:** system/002-catalogs-playbooks-and-routing
**Level:** 2
**Status:** Complete
**Date:** 2026-12-30
<!-- /ANCHOR:metadata -->

---

<!-- ANCHOR:criteria -->
## 2. CRITERIA

| AC-ID | REQ | Given / When / Then | Verification | Status | Waiver | Verified-At |
|-------|-----|---------------------|--------------|--------|--------|-------------|
| AC-001 | REQ-001 | Given six catalogs and six playbooks, When the package validators run, Then none reports a violation | `validate_catalog_package.py` and `validate-playbook-package.cjs` report 0 violations (`feature-catalog/feature-catalog.md:1`) | Met | - | - |
| AC-002 | REQ-002 | Given every playbook prompt, When `check-routing.py` runs, Then mode, intent and pages match | `66 prompts route as expected` (`scripts/check-routing.py:1`) | Met | - | - |
| AC-003 | REQ-003 | Given the new files, When their commands are compared with the references, Then none is unknown | The comparison reports no unknown command or flag for all five packets (`cli-proton-pass/references/command-reference.md:1`) | Met | - | - |
| AC-004 | REQ-004 | Given the scripts, When ShellCheck and the Python compiler run, Then both exit 0 | `shellcheck` and `py_compile` exit 0 (`.github/workflows/checks.yml:37`) | Met | - | - |
| AC-005 | REQ-005 | Given the changed files, When the privacy check scans them, Then it finds nothing | `privacy-check.py --staged` prints `clean` (`scripts/privacy-check.py:1`) | Met | - | - |
<!-- /ANCHOR:criteria -->

---

<!-- ANCHOR:closure -->
## 3. CLOSURE STATEMENT

**Closeable:** Yes

Every criterion is met.
<!-- /ANCHOR:closure -->
