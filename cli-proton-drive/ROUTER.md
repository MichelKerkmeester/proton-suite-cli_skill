---
title: "Proton Drive CLI Router"
description: "Sibling router for cli-proton-drive: the intent signals, the resource map and the no-match checklist a reader parses first."
trigger_phrases:
  - "proton drive cli router"
  - "proton drive cli routing"
  - "cli-proton-drive router"
importance_tier: normal
contextType: general
version: 1.0.5.0
router_state: active
skill_pointer: SKILL.md
---

# Proton Drive CLI Router

The machine router for [`SKILL.md`](./SKILL.md). `SKILL.md` keeps the short routing prose and the
link that points here. This file holds the declaration a reader parses to decide what loads.

---

## 1. OVERVIEW

### Purpose

The request signals cover command and flag lookup, install and sign-in, complete Drive tasks and
fault diagnosis. The router selects from the four skill-local reference files: the command
reference, the install and auth guide, the workflow collection and the troubleshooting guide.

The router answers one question: given a request, which skill-local resources load, in what order, and
what happens when nothing matches. Every path below stays inside this skill folder, and no resource
other than `DEFAULT_RESOURCE` loads before an intent selects it.

### Usage

- Scaffolding the sibling router that `SKILL.md` links to.
- Deciding which skill-local resources a request loads, and in what order.
- Checking what happens when no intent matches.

---

## 2. INTENT MODEL

- `COMMAND_LOOKUP` fires on phrases such as "proton drive commands", "proton-drive flags", "filesystem upload options", "sharing set-url syntax", "album delete options" and "conflict strategy values". It loads `references/command-reference.md`.
- `INSTALL_AND_AUTH` fires on phrases such as "install proton drive cli", "proton-drive checksum", "proton drive auth login", "where are proton drive credentials stored", "proton drive logout" and "uninstall proton drive". It loads `references/install-and-auth.md`.
- `WORKFLOWS` fires on phrases such as "upload folder to proton drive", "download from proton drive", "share a proton drive folder", "create a proton drive link", "empty proton drive trash", "proton drive takeout" and "upload photos to proton drive". It loads `references/drive-workflows.md` and then `references/command-reference.md`.
- `TROUBLESHOOTING` fires on phrases such as "proton drive error", "proton drive not working", "proton drive login fails", "proton drive conflict prompt", "proton drive illegal instruction" and "proton drive delete fails". It loads `references/troubleshooting.md`.

The default resource loads before intent scoring on every matched run. A request that matches no keyword
returns `UNKNOWN_FALLBACK` with the checklist below.

---

## 3. MACHINE ROUTER

The one machine-readable projection of the intent model above, written as `## MACHINE ROUTER` so every
reader finds it. This section is the last in the file, and it holds the only pseudocode.

```python
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent
RESOURCE_BASES = (SKILL_ROOT / "references", SKILL_ROOT / "assets")

# The document every run loads before intent scoring.
DEFAULT_RESOURCE = "references/command-reference.md"

INTENT_SIGNALS = {
    "COMMAND_LOOKUP": {
        "weight": 4,
        "keywords": [
            "proton drive commands",
            "proton-drive flags",
            "filesystem upload options",
            "sharing set-url syntax",
            "album delete options",
            "conflict strategy values",
        ],
    },
    "INSTALL_AND_AUTH": {
        "weight": 4,
        "keywords": [
            "install proton drive cli",
            "proton-drive checksum",
            "proton drive auth login",
            "where are proton drive credentials stored",
            "proton drive logout",
            "uninstall proton drive",
        ],
    },
    "WORKFLOWS": {
        "weight": 4,
        "keywords": [
            "upload folder to proton drive",
            "download from proton drive",
            "share a proton drive folder",
            "create a proton drive link",
            "empty proton drive trash",
            "proton drive takeout",
            "upload photos to proton drive",
        ],
    },
    "TROUBLESHOOTING": {
        "weight": 4,
        "keywords": [
            "proton drive error",
            "proton drive not working",
            "proton drive login fails",
            "proton drive conflict prompt",
            "proton drive illegal instruction",
            "proton drive delete fails",
        ],
    },
}

RESOURCE_MAP = {
    "COMMAND_LOOKUP": ["references/command-reference.md"],
    "INSTALL_AND_AUTH": ["references/install-and-auth.md"],
    "WORKFLOWS": ["references/drive-workflows.md", "references/command-reference.md"],
    "TROUBLESHOOTING": ["references/troubleshooting.md"],
}

UNKNOWN_FALLBACK_CHECKLIST = [
    "Confirm the task intent: commands, install and auth, workflow or troubleshooting",
    "Provide one concrete Proton Drive path, local path or command",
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
    text = str(request).lower()
    scores = {}
    for intent, spec in INTENT_SIGNALS.items():
        hits = sum(spec["weight"] for keyword in spec["keywords"] if keyword in text)
        if hits:
            scores[intent] = hits
    if not scores:
        return []
    ordered = sorted(scores, key=lambda name: scores[name], reverse=True)
    selected = [DEFAULT_RESOURCE]
    for intent in ordered:
        for path in RESOURCE_MAP[intent]:
            if path not in selected:
                selected.append(path)
    return [path for path in selected if path in inventory]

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
