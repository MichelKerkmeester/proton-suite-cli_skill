---
title: "Proton VPN CLI Router"
description: "Sibling router for cli-proton-vpn: the intent signals, the resource map and the no-match checklist a reader parses first."
trigger_phrases:
  - "cli-proton-vpn router"
  - "cli-proton-vpn routing"
importance_tier: normal
contextType: general
version: 1.0.5.0
router_state: active
skill_pointer: SKILL.md
---

# Proton VPN CLI Router

The machine router for [`SKILL.md`](./SKILL.md). `SKILL.md` keeps the short routing prose and the
link that points here; this file holds the declaration a reader parses to decide what loads.

---

## 1. OVERVIEW

### Purpose

Requests about the Proton VPN CLI cluster into connection work, location discovery, settings changes, sign-in and install, and troubleshooting. The router selects from the command reference, the install and authentication guide, the workflow set and the troubleshooting guide.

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

- `CONNECT`: fires on connect, disconnect and status phrases such as "connect proton vpn", "connect to a vpn server", "disconnect vpn" and "vpn status". Loads `references/command-reference.md` then `references/vpn-workflows.md`.
- `LOCATION_DISCOVERY`: fires on server choice phrases such as "vpn server in Germany", "list proton vpn countries", "cities list", "vpn server id" and "secure core server". Loads `references/command-reference.md` then `references/vpn-workflows.md`.
- `SETTINGS`: fires on setting phrases such as "vpn kill switch", "netshield", "vpn custom dns", "ipv6 setting", "vpn accelerator", "moderate nat", "vpn port forwarding" and "proton vpn config". Loads `references/command-reference.md`, `references/vpn-workflows.md` and `references/troubleshooting.md`.
- `INSTALL_AUTH`: fires on install and sign-in phrases such as "install proton vpn cli", "proton vpn sign in", "proton vpn sign out", "proton vpn two factor authentication", "proton vpn security key" and "where are proton vpn credentials stored". Loads `references/command-reference.md`, `references/install-and-auth.md` and `references/troubleshooting.md`.
- `PLATFORM_LIMITS`: fires on platform phrases such as "proton vpn cli on macos", "proton vpn cli on windows", "proton vpn headless", "proton vpn beside the app" and "proton vpn ssh session warning". Loads `references/command-reference.md`, `references/install-and-auth.md` and `references/troubleshooting.md`.
- `TROUBLESHOOT`: fires on failure phrases such as "proton vpn not connecting", "proton vpn error", "kill switch owned by another user", "invalid country code", "invalid dns address" and "openvpn warning". Loads `references/command-reference.md` then `references/troubleshooting.md`.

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
DEFAULT_RESOURCE = "references/command-reference.md"

INTENT_SIGNALS = {
    "CONNECT": {"weight": 4, "keywords": ["connect proton vpn", "connect to a vpn server", "disconnect vpn", "vpn status"]},
    "LOCATION_DISCOVERY": {"weight": 4, "keywords": ["vpn server in Germany", "list proton vpn countries", "cities list", "vpn server id", "secure core server"]},
    "SETTINGS": {"weight": 4, "keywords": ["vpn kill switch", "netshield", "vpn custom dns", "ipv6 setting", "vpn accelerator", "moderate nat", "vpn port forwarding", "proton vpn config"]},
    "INSTALL_AUTH": {"weight": 4, "keywords": ["install proton vpn cli", "proton vpn sign in", "proton vpn sign out", "proton vpn two factor authentication", "proton vpn security key", "where are proton vpn credentials stored"]},
    "PLATFORM_LIMITS": {"weight": 4, "keywords": ["proton vpn cli on macos", "proton vpn cli on windows", "proton vpn headless", "proton vpn beside the app", "proton vpn ssh session warning"]},
    "TROUBLESHOOT": {"weight": 4, "keywords": ["proton vpn not connecting", "proton vpn error", "kill switch owned by another user", "invalid country code", "invalid dns address", "openvpn warning"]},
}

RESOURCE_MAP = {
    "CONNECT": ["references/command-reference.md", "references/vpn-workflows.md"],
    "LOCATION_DISCOVERY": ["references/command-reference.md", "references/vpn-workflows.md"],
    "SETTINGS": ["references/command-reference.md", "references/vpn-workflows.md", "references/troubleshooting.md"],
    "INSTALL_AUTH": ["references/command-reference.md", "references/install-and-auth.md", "references/troubleshooting.md"],
    "PLATFORM_LIMITS": ["references/command-reference.md", "references/install-and-auth.md", "references/troubleshooting.md"],
    "TROUBLESHOOT": ["references/command-reference.md", "references/troubleshooting.md"],
}

# Every key above must appear in both maps, and every path must resolve inside this folder.
# An intent that deliberately loads nothing may be listed in NO_LOAD_INTENTS, which is the only way a key may sit
# outside RESOURCE_MAP or map to an empty list; that list is checked, so an intent that loses its resources by
# accident still fails. A markdown file at this router's own root, which no leaf manifest lists, may be routed by
# declaring it in ROOT_RESOURCES and referencing it from a RESOURCE_MAP entry.
# None of these three patterns is available to a hub router.
UNKNOWN_FALLBACK_CHECKLIST = [
    "Confirm the VPN task: connect, disconnect, status, settings, sign-in or install.",
    "State the Linux distribution or the exact Proton VPN error.",
    "Confirm the target server, country or setting and whether a yes was given.",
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
    for intent, signal in INTENT_SIGNALS.items():
        hits = sum(1 for keyword in signal["keywords"] if keyword.lower() in text)
        if hits:
            scores[intent] = signal["weight"] * hits
    if not scores:
        return []
    ordered = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    selected = [DEFAULT_RESOURCE]
    for intent, _score in ordered:
        selected.extend(RESOURCE_MAP[intent])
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
