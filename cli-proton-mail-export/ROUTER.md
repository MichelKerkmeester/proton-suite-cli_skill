---
title: "Proton Mail Export Router"
description: "Sibling router for cli-proton-mail-export: the intent signals, the resource map and the no-match checklist a reader parses first."
trigger_phrases:
  - "cli-proton-mail-export router"
  - "cli-proton-mail-export routing"
  - "proton mail export resource map"
importance_tier: normal
contextType: general
version: 1.0.0.0
router_state: active
skill_pointer: SKILL.md
---

# Proton Mail Export Router

The machine router for [`SKILL.md`](./SKILL.md). `SKILL.md` keeps the short routing prose and the
link that points here. This file holds the declaration a reader parses to decide what loads.

---

## 1. OVERVIEW

### Purpose

Requests about Proton Mail Export reach this skill through backup and restore phrases, install and sign-in phrases, failure phrases and command lookup phrases. The router selects from the operation workflows, the command reference, the install and sign-in guide and the troubleshooting guide.

The router answers one question: given a request, which skill-local resources load, in what order, and
what happens when nothing matches. Every path below stays inside this skill folder, and no resource
other than `DEFAULT_RESOURCE` loads before an intent selects it.

### Usage

- Scaffolding the sibling router that `SKILL.md` links to.
- Deciding which skill-local resources a request loads, and in what order.
- Checking what happens when no intent matches.

---

## 2. INTENT MODEL

A skill may name its intent map `INTENT_MODEL` instead of `INTENT_SIGNALS`, the name this template and the replay
reader both accept. Declaring both is legal only when they mirror each other exactly, in keys and in keywords.
Otherwise keep one. A router may also route by pseudocode alone with no map at all, which suits a skill that loads
its whole reference set on any match, because a hub's map is the one thing this flexibility never relaxes.

- `BACKUP`: fires on "proton mail export", "backup proton mail", "export mailbox to eml" and "backup mailbox". Loads `references/export-workflows.md`, `references/command-reference.md` and `references/install-and-auth.md`.
- `RESTORE`: fires on "restore proton mail backup", "restore proton mail", "restore backup" and "import eml". Loads `references/export-workflows.md`, `references/command-reference.md` and `references/troubleshooting.md`.
- `INSTALL_AUTH`: fires on "install proton mail export", "proton mail export login", "proton mail export sign in" and "proton mail export password". Loads `references/install-and-auth.md` and `references/command-reference.md`.
- `TROUBLESHOOT`: fires on "proton mail export error", "proton mail export not working", "proton mail export flags" and "proton mail export exit code". Loads `references/troubleshooting.md` and `references/command-reference.md`.
- `COMMAND_LOOKUP`: fires on "proton mail export command", "proton-mail-export-cli flags", "proton mail export options" and "et_operation". Loads `references/command-reference.md`.

Keep this section and the machine block below in sync. When a row changes here, change the matching map entry.

---

## 3. MACHINE ROUTER

The one machine-readable projection of the intent model above, written as `## MACHINE ROUTER` so every
reader finds it. This section is the last in the file, and it holds the only pseudocode.

```python
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent
RESOURCE_BASES = (SKILL_ROOT / "references", SKILL_ROOT / "assets")

# The document every run loads before intent scoring.
DEFAULT_RESOURCE = "references/export-workflows.md"

INTENT_SIGNALS = {
    "BACKUP": {
        "weight": 4,
        "keywords": ["proton mail export", "backup proton mail", "export mailbox to eml", "backup mailbox"],
    },
    "RESTORE": {
        "weight": 4,
        "keywords": ["restore proton mail backup", "restore proton mail", "restore backup", "import eml"],
    },
    "INSTALL_AUTH": {
        "weight": 3,
        "keywords": ["install proton mail export", "proton mail export login", "proton mail export sign in", "proton mail export password"],
    },
    "TROUBLESHOOT": {
        "weight": 3,
        "keywords": ["proton mail export error", "proton mail export not working", "proton mail export flags", "proton mail export exit code"],
    },
    "COMMAND_LOOKUP": {
        "weight": 2,
        "keywords": ["proton mail export command", "proton-mail-export-cli flags", "proton mail export options", "et_operation"],
    },
}

RESOURCE_MAP = {
    "BACKUP": ["references/export-workflows.md", "references/command-reference.md", "references/install-and-auth.md"],
    "RESTORE": ["references/export-workflows.md", "references/command-reference.md", "references/troubleshooting.md"],
    "INSTALL_AUTH": ["references/install-and-auth.md", "references/command-reference.md"],
    "TROUBLESHOOT": ["references/troubleshooting.md", "references/command-reference.md"],
    "COMMAND_LOOKUP": ["references/command-reference.md"],
}

# Every key above must appear in both maps, and every path must resolve inside this folder.
# An intent that deliberately loads nothing may be listed in NO_LOAD_INTENTS, which is the only way a key may sit
# outside RESOURCE_MAP or map to an empty list. That list is checked, so an intent that loses its resources by
# accident still fails. A markdown file at this router's own root, which no leaf manifest lists, may be routed by
# declaring it in ROOT_RESOURCES and referencing it from a RESOURCE_MAP entry.
# None of these three patterns is available to a hub router.
UNKNOWN_FALLBACK_CHECKLIST = [
    "Confirm the task intent",
    "Provide one concrete input or expected output",
    "Confirm the verification command set before completion",
]

def discover_markdown_resources() -> set[str]:
    docs = []
    for base in RESOURCE_BASES:
        if base.exists():
            docs.extend(path for path in base.rglob("*.md") if path.is_file())
    return {doc.relative_to(SKILL_ROOT).as_posix() for doc in docs}

def _guard_in_skill(relative_path: str) -> str:
    resolved = (SKILL_ROOT / relative_path).resolve()
    resolved.relative_to(SKILL_ROOT)
    if resolved.suffix.lower() != ".md":
        raise ValueError(f"Only skill-local markdown resources are routable: {relative_path}")
    return resolved.relative_to(SKILL_ROOT).as_posix()

def select_resources_for_request(request, inventory):
    text = request.lower()
    selected = []
    for intent, signal in INTENT_SIGNALS.items():
        if any(keyword in text for keyword in signal["keywords"]):
            selected.extend(RESOURCE_MAP[intent])
    if not selected:
        return []
    ordered = [DEFAULT_RESOURCE] + selected
    return [path for index, path in enumerate(ordered) if path not in ordered[:index]]

def route_resources(request):
    inventory = discover_markdown_resources()
    selected = select_resources_for_request(request, inventory)
    if not selected:
        return {"load_level": "UNKNOWN_FALLBACK", "needs_disambiguation": True, "resources": [], "checklist": UNKNOWN_FALLBACK_CHECKLIST}

    loaded = []
    for relative_path in selected:
        guarded = _guard_in_skill(relative_path)
        if guarded in inventory and guarded not in loaded:
            load(guarded)
            loaded.append(guarded)
    return {"resources": loaded}
```

A request that matches no intent returns `UNKNOWN_FALLBACK` with that checklist, never a silent default
and never an empty result. Replace `select_resources_for_request` with the domain-specific selection
logic, and keep the guarded load: the guard is what keeps a path inside this skill folder.
