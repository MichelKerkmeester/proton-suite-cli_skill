---
title: "Skilled Proton Suite Router — stage-one only"
description: "First-class stage-two control document at the skilled-proton-suite hub root; hub-router.json plus mode-registry.json own mode selection and this leafless router owns no second-stage leaf sets until an author promotes it to active."
trigger_phrases:
  - "skilled-proton-suite smart routing"
  - "skilled-proton-suite surface router"
  - "skilled-proton-suite leaf routing"
importance_tier: normal
contextType: general
version: 1.0.0.0
router_state: stage1-only
skill_pointer: SKILL.md
---

# Skilled Proton Suite Router — stage-one only

This is skilled-proton-suite's stage-two control document, first-class at the hub root as
`ROUTER.md`. The hub selects a workflow mode in [`hub-router.json`](hub-router.json);
mode identity lives in [`mode-registry.json`](mode-registry.json). This router
declares `router_state: stage1-only`, so it owns no second-stage leaf selection:
routing delegates entirely to stage one until an author promotes it to `active`
with a concrete `INTENT_SIGNALS` / `RESOURCE_MAP`.

## 1. OVERVIEW

Stage one picks the workflow mode. The stage-two maps in section 2 stay empty
until promotion, and section 4 carries the routing prose the hub `SKILL.md`
points at.

---

## 2. MACHINE-READABLE ROUTER

```python
# Leafless by construction: stage-one mode selection is the whole routing story.
DEFAULT_RESOURCE = []

INTENT_SIGNALS = {}

RESOURCE_MAP = {}

SHARED_CONTROL_RESOURCES = []
```

---

## 3. PROMOTION

Replace `router_state: stage1-only` with `router_state: active` only after
authoring non-empty equal-key `INTENT_SIGNALS` / `RESOURCE_MAP` entries whose
packet-qualified or shared-alias paths resolve on disk and map to typed
`(workflowMode, leafResourceId)` pairs in `leaf-manifest.json`.

---

## 4. MACHINE ROUTER

The hub routing prose, which `SKILL.md` no longer carries. It declares no map of its
own: the stage-two block in section 2 stays the only one.

> **Compiled routing (default-on, flag-gated, additive).** Resolve the mode via the compiled router contract first:
> ```bash
> node .skilled/bin/compiled-route.cjs --hub skilled-proton-suite --prompt-file <task-file>
> ```
> Write the task to `<task-file>` with your file-write tool first. Never pass it through a heredoc, because a task line that matches the delimiter ends it and runs the lines after it as shell.
> Follow the returned decision: `route` (use its `targets`), `clarify`/`defer` (disambiguate), `reject` (refuse). On a `{"servingAuthority":"legacy"}` sentinel or any error, use the registry routing in SMART ROUTING. The front door self-gates on serving-authority. Compiled routing is now the default for `skilled-proton-suite`. Set `SPECKIT_COMPILED_ROUTING=0` to force legacy routing fleet-wide. That variable is the explicit kill-switch.

A fresh skilled-proton-suite ships without a compiled activation manifest, so the directive
above returns the legacy sentinel until the hub is activated.

The compiled router reads the fallback checklist below.

```python
UNKNOWN_FALLBACK_CHECKLIST = [
    "Name the Proton product: Pass, Drive, VPN, Mail Bridge or Mail Export.",
    "Say whether the request only reads, changes something or deletes something.",
    "Name the vault, path, server or account address it is about, never a password or token.",
]
UNKNOWN_FALLBACK = {
    "load_level": "UNKNOWN_FALLBACK",
    "needs_disambiguation": True,
    "resources": [],
    "checklist": UNKNOWN_FALLBACK_CHECKLIST,
}
```
