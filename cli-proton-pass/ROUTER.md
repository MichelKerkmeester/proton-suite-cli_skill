---
title: "Proton Pass Router"
description: "Sibling router for cli-proton-pass: the intent signals, the resource map and the no-match checklist a reader parses first."
trigger_phrases:
  - "cli-proton-pass router"
  - "cli-proton-pass routing"
  - "proton pass resource map"
importance_tier: normal
contextType: general
version: 1.0.0.0
router_state: active
skill_pointer: SKILL.md
---

# Proton Pass Router

The machine router for [`SKILL.md`](./SKILL.md). `SKILL.md` keeps the short routing prose and the
link that points here; this file holds the declaration a reader parses to decide what loads.

---

## 1. OVERVIEW

### Purpose

Requests about Proton Pass reach this skill through agent token phrases, secret injection phrases, vault and item phrases, sharing phrases, SSH key phrases, export phrases, install and sign-in phrases, failure phrases and command lookup phrases. The router selects from the task workflows, the command reference, the install and sign-in guide and the troubleshooting guide.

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
reader both accept. Declaring both is legal only when they mirror each other exactly, in keys and in keywords;
otherwise keep one. A router may also route by pseudocode alone with no map at all, which suits a skill that loads
its whole reference set on any match, because a hub's map is the one thing this flexibility never relaxes.

- `AGENT_ACCESS`: fires on "proton pass agent token", "create agent token", "grant agent access", "proton pass agent monitor", "proton pass agent reason" and "pass-cli agent". Loads `references/pass-workflows.md`, `references/command-reference.md` and `references/install-and-auth.md`.
- `SECRET_USE`: fires on "proton pass inject", "inject secrets into template", "proton pass run", "pass secret to script", "use proton pass secret in script" and "pass-cli run". Loads `references/pass-workflows.md` and `references/command-reference.md`.
- `VAULT_ITEMS`: fires on "proton pass vault", "proton pass item", "store a password in proton pass", "create login item", "move item to folder" and "proton pass folder". Loads `references/pass-workflows.md` and `references/command-reference.md`.
- `SHARE_ACCESS`: fires on "share vault", "share item", "proton pass share", "proton pass invite", "personal access token" and "proton pass pat". Loads `references/pass-workflows.md` and `references/command-reference.md`.
- `SSH_KEYS`: fires on "proton pass ssh agent", "ssh-agent", "store ssh key in proton pass", "import ssh key" and "ssh-agent daemon". Loads `references/pass-workflows.md` and `references/command-reference.md`.
- `EXPORT_BACKUP`: fires on "export proton pass", "proton pass archive", "backup proton pass vaults" and "pass-cli export". Loads `references/pass-workflows.md` and `references/command-reference.md`.
- `INSTALL_AUTH`: fires on "install proton pass cli", "proton pass login", "proton pass sign in", "proton pass logout", "pass-cli login" and "checksum". Loads `references/install-and-auth.md` and `references/command-reference.md`.
- `TROUBLESHOOT`: fires on "proton pass error", "pass-cli error", "proton pass not working", "proton pass docs differ" and "proton pass keyring". Loads `references/troubleshooting.md` and `references/command-reference.md`.
- `COMMAND_LOOKUP`: fires on "proton pass command", "pass-cli flags", "pass-cli help", "proton pass options" and "proton pass totp". Loads `references/command-reference.md`.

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
DEFAULT_RESOURCE = "references/pass-workflows.md"

INTENT_SIGNALS = {
    "AGENT_ACCESS": {
        "weight": 4,
        "keywords": [
            "proton pass agent token",
            "create agent token",
            "grant agent access",
            "proton pass agent monitor",
            "proton pass agent reason",
            "pass-cli agent",
        ],
    },
    "SECRET_USE": {
        "weight": 4,
        "keywords": [
            "proton pass inject",
            "inject secrets into template",
            "proton pass run",
            "pass secret to script",
            "use proton pass secret in script",
            "pass-cli run",
        ],
    },
    "VAULT_ITEMS": {
        "weight": 3,
        "keywords": [
            "proton pass vault",
            "proton pass item",
            "store a password in proton pass",
            "create login item",
            "move item to folder",
            "proton pass folder",
        ],
    },
    "SHARE_ACCESS": {
        "weight": 3,
        "keywords": [
            "share vault",
            "share item",
            "proton pass share",
            "proton pass invite",
            "personal access token",
            "proton pass pat",
        ],
    },
    "SSH_KEYS": {
        "weight": 3,
        "keywords": [
            "proton pass ssh agent",
            "ssh-agent",
            "store ssh key in proton pass",
            "import ssh key",
            "ssh-agent daemon",
        ],
    },
    "EXPORT_BACKUP": {
        "weight": 3,
        "keywords": [
            "export proton pass",
            "proton pass archive",
            "backup proton pass vaults",
            "pass-cli export",
        ],
    },
    "INSTALL_AUTH": {
        "weight": 3,
        "keywords": [
            "install proton pass cli",
            "proton pass login",
            "proton pass sign in",
            "proton pass logout",
            "pass-cli login",
            "checksum",
        ],
    },
    "TROUBLESHOOT": {
        "weight": 3,
        "keywords": [
            "proton pass error",
            "pass-cli error",
            "proton pass not working",
            "proton pass docs differ",
            "proton pass keyring",
        ],
    },
    "COMMAND_LOOKUP": {
        "weight": 2,
        "keywords": [
            "proton pass command",
            "pass-cli flags",
            "pass-cli help",
            "proton pass options",
            "proton pass totp",
        ],
    },
}

RESOURCE_MAP = {
    "AGENT_ACCESS": [
        "references/pass-workflows.md",
        "references/command-reference.md",
        "references/install-and-auth.md",
    ],
    "SECRET_USE": ["references/pass-workflows.md", "references/command-reference.md"],
    "VAULT_ITEMS": ["references/pass-workflows.md", "references/command-reference.md"],
    "SHARE_ACCESS": ["references/pass-workflows.md", "references/command-reference.md"],
    "SSH_KEYS": ["references/pass-workflows.md", "references/command-reference.md"],
    "EXPORT_BACKUP": ["references/pass-workflows.md", "references/command-reference.md"],
    "INSTALL_AUTH": ["references/install-and-auth.md", "references/command-reference.md"],
    "TROUBLESHOOT": ["references/troubleshooting.md", "references/command-reference.md"],
    "COMMAND_LOOKUP": ["references/command-reference.md"],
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
