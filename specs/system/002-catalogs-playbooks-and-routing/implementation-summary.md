---
title: "Implementation Summary"
description: "Requests in ordinary words now reach the right Proton tool and page, and the hub and every tool have a feature catalog and a tested playbook."
trigger_phrases:
  - "proton suite catalogs and routing implementation summary"
importance_tier: "normal"
contextType: "general"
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
<!-- SPECKIT_TEMPLATE_SOURCE: impl-summary-core | v2.4 -->
# Implementation Summary

<!-- SPECKIT_LEVEL: 2 -->

---

<!-- ANCHOR:metadata -->
## Metadata

| Field | Value |
|-------|-------|
| **Spec Folder** | 002-catalogs-playbooks-and-routing |
| **Completed** | 2026-12-30 |
| **Level** | 2 |
<!-- /ANCHOR:metadata -->

---

<!-- ANCHOR:what-built -->
## What Was Built

Requests in ordinary words now reach the right Proton tool and page. The hub and every tool have a feature catalog to look things up in and a playbook to test them with.

### Files Changed

| File | Action | Purpose |
|------|--------|---------|
| `feature-catalog/`, `cli-proton-*/feature-catalog/` | Created | What the hub and each tool can do |
| `manual-testing-playbook/`, `cli-proton-*/manual-testing-playbook/` | Created or extended | 72 test prompts |
| `ROUTER.md`, `cli-proton-*/ROUTER.md` | Changed | Routing |
| `hub-router.json`, `mode-registry.json`, `description.json`, `graph-metadata.json`, `leaf-manifest.json` | Removed | The hub `ROUTER.md` holds all routing |
| `scripts/check-routing.py` | Created | Replays every prompt |
| `scripts/`, `.githooks/`, `shared/scripts/` | Changed | One code standard |
| `README.md`, `AGENTS.md` | Rewritten | The shared style |
| `PRIVACY.md`, `cli-proton-*/PRIVACY.md` | Created | What the AI can see and do with the data, per tool |
| `cli-proton-*/README.md` | Rewritten | What you can do and ask per tool |
<!-- /ANCHOR:what-built -->

---

<!-- ANCHOR:how-delivered -->
## How It Was Delivered

Five workers wrote one catalog and one playbook each, from the checked references only. Their prompts were written before the new keywords, so they served as the first blind test. A script then compared every command and flag in their pages with the references, and the safety scenarios were read by hand.

The routers were scored on prompts written after the keywords of that round:

- **First set**: 25 of 34 reached the right page.
- **Second set**: 24 of 33. One of the nine misses went to a wrong page, and the others found no keyword.
- **Third set**: 20 of 25. One miss went to a wrong page.

For the privacy pages, 20 new questions gave 18 hits at first, and two of three control prompts wrongly opened a privacy page. The keywords were narrowed after that.

The words behind these misses were added afterwards, so a later score on the same sets proves nothing new.
<!-- /ANCHOR:how-delivered -->

---

<!-- ANCHOR:decisions -->
## Key Decisions

| Decision | Why |
|----------|-----|
| A keyword matches when all its words are in the request | Fixed phrases missed ordinary sentences |
| Only the best intent loads, or both on a tie | Weak matches loaded pages nobody needed |
| An error outranks other words | A request with an error in it needs the fix first |
| No keyword means choosing by meaning, then asking | Most misses found no keyword, and an agent can read the table |
| "Proton Mail" alone gets a question | It can mean Mail Bridge or Mail Export |
| Everything ships as v1.0.0.0 | The operator wants one first version. The later entries were merged into it, and Git keeps them |
| No Skill Advisor files and no routing JSON | The operator wants a repository that routes on its own from `ROUTER.md`. The hub checks of Skilled that need those files no longer apply |
| The privacy pages are about the AI and not about Proton | The operator asked what an AI can see and do with the data. The first version answered the wrong question |
| Quoted text never picks a route | It can come from someone else |
| The tie-break order is the order of the work | A connection and a secret come before the step that uses them, storage after it |
<!-- /ANCHOR:decisions -->

---

<!-- ANCHOR:verification -->
## Verification

| Check | Result |
|-------|--------|
| `check-routing.py` | PASS, 72 prompts |
| `check-structure.py` | PASS, 5 packets agree |
| `validate_catalog_package.py` | PASS, 6 packages |
| `validate-playbook-package.cjs` | PASS, 6 packages |
| `validate-playbook-topology.cjs` on the hub playbook | PASS, 12 scenarios |
| Hub checks of Skilled (`parent-skill-check.cjs`, `validate_skill_package.py`) | Do not apply: they need the advisor files and real files in `changelog/`, and the operator chose otherwise |
| `package_skill.py --check --strict` | PASS, 5 packets |
| `check_changelog_shape.py` | PASS, 6 files |
| ShellCheck and `py_compile` | PASS |
<!-- /ANCHOR:verification -->

---

<!-- ANCHOR:limitations -->
## Known Limitations

1. **No live agent run.** The prompts were replayed through the routers. Whether an agent waits for a yes needs a run of the playbooks.
2. **No live account test.** No Proton tool was installed or signed in.
3. **Privacy facts have a date.** They come from Proton's public source code and documentation on 30 December 2026 and were not tested on a live account.
4. **Keywords have limits.** About one unseen prompt in five found no keyword in the last round. The router then tells the agent to choose by meaning.
<!-- /ANCHOR:limitations -->
