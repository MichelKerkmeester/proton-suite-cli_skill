---
title: "Proton Mail Bridge CLI Router"
description: "Sibling router for cli-proton-mail-bridge: the intent signals, the resource map and the no-match checklist a reader parses first."
trigger_phrases:
  - "proton mail bridge router"
  - "proton mail bridge routing"
  - "proton mail bridge intent signals"
importance_tier: normal
contextType: general
version: 1.0.5.0
router_state: active
skill_pointer: SKILL.md
---

# Proton Mail Bridge CLI Router

The machine router for [`SKILL.md`](./SKILL.md). `SKILL.md` keeps the short routing prose and the
link that points here. This file holds the declaration a reader parses to decide what loads.

---

## 1. OVERVIEW

### Purpose

This packet receives requests about local IMAP and SMTP access through Proton Mail Bridge. The
families of signals cover the interactive shell commands and launch flags, installation and sign-in,
end to end tasks and error diagnosis. The router selects from the packet's four reference files and
the command reference always loads first.

The router answers one question: given a request, which skill-local resources load, in what order and
what happens when nothing matches. Every path below stays inside this skill folder, and no resource
other than `DEFAULT_RESOURCE` loads before an intent selects it.

### Usage

- Scaffolding the sibling router that `SKILL.md` links to.
- Deciding which skill-local resources a request loads and in what order.
- Checking what happens when no intent matches.

---

## 2. INTENT MODEL

- `COMMANDS`: fires on command and flag lookup such as "what does bridge info print", "list bridge shell commands" or "bridge cli flags". Loads `references/command-reference.md`.
- `INSTALL_AUTH`: fires on setup and credential work such as "install proton mail bridge", "how do I sign in to bridge" or "where does bridge store my password". Loads `references/command-reference.md` then `references/install-and-auth.md`.
- `WORKFLOWS`: fires on a full task such as "set up a mail client with bridge", "change the bridge imap port" or "repair my proton bridge accounts". Loads `references/command-reference.md` then `references/bridge-workflows.md`.
- `TROUBLESHOOTING`: fires on an error or a difference from the docs such as "bridge cannot connect to the proton servers", "bridge certificate is not trusted" or "macos bridge command fails from the support page". Loads `references/command-reference.md` then `references/troubleshooting.md`.

The list above and the maps in Section 3 stay in sync. Each row names the same key and the same files.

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
    "COMMANDS": {
        "weight": 4,
        "keywords": [
            "bridge commands",
            "bridge cli flags",
            "bridge shell commands",
            "bridge info command",
            "bridge cli options",
            "list bridge commands",
            "protonmail-bridge --cli",
            "protonmail-bridge --version",
        ],
    },
    "INSTALL_AUTH": {
        "weight": 4,
        "keywords": [
            "install proton mail bridge",
            "proton mail bridge install",
            "sign in to bridge",
            "bridge login",
            "protonmail-bridge login",
            "bridge keychain",
            "bridge credentials",
            "bridge environment variables",
            "sign out of bridge",
            "uninstall proton mail bridge",
        ],
    },
    "WORKFLOWS": {
        "weight": 4,
        "keywords": [
            "set up a mail client with bridge",
            "configure a mail client for proton mail",
            "change the bridge imap port",
            "change the bridge smtp port",
            "bridge certificate install",
            "repair my proton bridge accounts",
            "reset proton mail bridge",
            "add an account to proton mail bridge",
        ],
    },
    "TROUBLESHOOTING": {
        "weight": 4,
        "keywords": [
            "bridge not working",
            "bridge cannot connect to the proton servers",
            "bridge certificate is not trusted",
            "bridge login failed",
            "bridge keychain error",
            "bridge port occupied",
            "bridge bad event",
            "macos bridge command fails from the support page",
            "bridge password manager error",
        ],
    },
}

RESOURCE_MAP = {
    "COMMANDS": ["references/command-reference.md"],
    "INSTALL_AUTH": ["references/command-reference.md", "references/install-and-auth.md"],
    "WORKFLOWS": ["references/command-reference.md", "references/bridge-workflows.md"],
    "TROUBLESHOOTING": ["references/command-reference.md", "references/troubleshooting.md"],
}

# Every key above must appear in both maps, and every path must resolve inside this folder.
# An intent that deliberately loads nothing may be listed in NO_LOAD_INTENTS, which is the only way a key may sit
# outside RESOURCE_MAP or map to an empty list; that list is checked, so an intent that loses its resources by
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

def select_resources_for_request(request: str, inventory: set[str]) -> list[str]:
    lowered = request.lower()
    matched = []
    for intent, signal in INTENT_SIGNALS.items():
        score = sum(1 for keyword in signal["keywords"] if keyword in lowered)
        if score:
            matched.append((signal["weight"] * score, intent))
    if not matched:
        return []
    matched.sort(key=lambda item: (-item[0], list(INTENT_SIGNALS).index(item[1])))
    selected = [DEFAULT_RESOURCE]
    for _score, intent in matched:
        for path in RESOURCE_MAP.get(intent, []):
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
