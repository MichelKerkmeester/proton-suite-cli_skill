---
title: "Proton Mail Bridge CLI Router"
description: "Router of cli-proton-mail-bridge: the intents, the pages each one loads and the question when nothing matches."
trigger_phrases:
  - "proton mail bridge router"
  - "proton mail bridge routing"
  - "proton mail bridge intent signals"
importance_tier: normal
contextType: general
version: 1.0.0.0
router_state: active
skill_pointer: SKILL.md
---

# Proton Mail Bridge CLI Router

Open this page after [`SKILL.md`](SKILL.md) and before any other page of this packet. It says which pages a request needs.

---

## 1. OVERVIEW

### Purpose

One request leads to one intent, and one intent loads only its own pages. The default page, `references/command-reference.md`, loads with every intent.

### Usage

1. Find the intent in the table below.
2. Load the pages of that row in the order they are listed.
3. No keyword fits? Read the first column and pick the row that fits by meaning.
4. Ask the fallback questions when no row fits either. Do not guess.

---

## 2. INTENT MODEL

| The request is about | Intent | Loads |
|---|---|---|
| Setting up a mail client or script, or changing how Bridge serves mail | `WORKFLOWS` | [command-reference](references/command-reference.md), [bridge-workflows](references/bridge-workflows.md) |
| Installing, signing in and out, and where credentials live | `INSTALL_AUTH` | [command-reference](references/command-reference.md), [install-and-auth](references/install-and-auth.md) |
| What the tool and your AI can do, what the AI sees and how to prevent misuse and leaks | `PRIVACY` | [command-reference](references/command-reference.md), [PRIVACY](PRIVACY.md) |
| An error, a warning or a sync problem | `TROUBLESHOOT` | [command-reference](references/command-reference.md), [troubleshooting](references/troubleshooting.md) |
| One shell command or launch flag | `COMMAND_LOOKUP` | [command-reference](references/command-reference.md) |

### How It Decides

- A keyword counts when all its words are in the request, in any order. "upload folder" also finds "uploading this folder".
- The longest keyword decides, so "ssh agent" says more than "agent".
- The weight settles a close call. A request with an error in it goes to troubleshooting first.
- A quoted sentence is left out. It is what a mail, a file or a note says, so it never picks the route.
- Two intents with the same score load both sets of pages.

---

## 3. MACHINE ROUTER

The same model for a reader that parses it. `scripts/check-routing.py` in the repository root runs this code against every playbook prompt.

```python
import re
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent
RESOURCE_BASES = (SKILL_ROOT / "references", SKILL_ROOT / "assets")
# Pages beside this file that a route may load.
ROOT_RESOURCES = ("PRIVACY.md",)

# The page every matched request loads first.
DEFAULT_RESOURCE = "references/command-reference.md"

INTENT_SIGNALS = {
    "WORKFLOWS": {
        "weight": 4,
        "keywords": [
            "mail client", "thunderbird", "address", "mailbox", "one address", "calendar app", "mail app",
            "outlook", "apple mail", "imap", "smtp", "port", "certificate", "add account", "second account",
            "repair", "reset", "send", "script", "split mode", "combined mode", "cache", "proxy", "telemetry",
            "all mail", "start over", "wipe", "clear data", "retiring", "hide",
        ],
    },
    "INSTALL_AUTH": {
        "weight": 6,
        "keywords": [
            "get on machine", "remove from this mac", "remove from this computer", "get rid of",
            "add to machine", "new laptop", "new computer", "new machine", "package", "ubuntu", "debian",
            "fedora", "install", "uninstall", "update the cli", "upgrade", "sign in", "sign out", "signed in",
            "signed out", "signing in", "log in", "log out", "logged in", "logout", "login", "2fa",
            "two factor", "security key", "newest version", "update", "checksum", "verify the download",
            "where stored", "keychain", "keyring", "connect account", "put on laptop", "where do i start",
            "credentials", "stored password", "keep my password", "keep password", "store my password",
        ],
    },
    "PRIVACY": {
        "weight": 7,
        "keywords": [
            "privacy", "leak", "misuse", "abuse", "ai see", "ai read", "ai do", "ai access", "ai know",
            "agent see", "agent know", "claude see", "claude read", "train on", "used for training",
            "can ai read", "you see", "you read", "sent to ai", "anthropic", "openai", "is private",
            "are private", "sends to proton", "send to proton", "proton see", "proton read", "proton know",
            "data protection", "gdpr", "send telemetry", "sends telemetry", "collect telemetry", "statistics",
            "can see", "can read", "does see", "does know", "keep a record", "keep records", "log my",
            "who reads", "who can read", "who can see", "is encrypted", "are encrypted", "is safe", "are safe",
            "trust proton", "leave my computer", "store my data", "data stored", "collect", "track me",
        ],
    },
    "TROUBLESHOOT": {
        "weight": 12,
        "keywords": [
            "error", "wrong", "wrong password", "no new mail", "not show", "denied", "another user", "stopped",
            "stops", "goes wrong", "went wrong", "what is wrong", "broke", "breaks", "hangs", "complains",
            "problem", "strange message", "not found", "fail", "failed", "failing", "crash", "broken", "stuck",
            "refuse", "timeout", "warning", "not working", "does not work", "doesn't work", "will not start",
            "won't start", "cannot", "what went wrong", "keeps asking", "not trusted", "not trust", "reject",
            "blocked", "get around", "occupied", "in use", "bad event", "missing mail", "out of sync",
            "not syncing", "no new mail", "password manager",
        ],
    },
    "COMMAND_LOOKUP": {
        "weight": 5,
        "keywords": [
            "command", "flag", "option", "syntax", "exit code", "which command", "list of commands",
            "help page", "arguments", "shell", "show password", "what do i run", "without a window",
            "instead of the window", "info", "version", "log level",
        ],
    },
}

RESOURCE_MAP = {
    "WORKFLOWS": ["references/command-reference.md", "references/bridge-workflows.md"],
    "INSTALL_AUTH": ["references/command-reference.md", "references/install-and-auth.md"],
    "PRIVACY": ["PRIVACY.md"],
    "TROUBLESHOOT": ["references/command-reference.md", "references/troubleshooting.md"],
    "COMMAND_LOOKUP": ["references/command-reference.md"],
}

# Names of the tool itself say nothing about the task, so they are left out before scoring.
TOOL_NAMES = ["proton mail bridge", "protonmail-bridge", "mail bridge", "proton bridge", "bridge cli", "bridge", "proton mail", "proton"]

# A quoted sentence is what a mail, file or note says. It is data and never picks the route.
QUOTED = re.compile(r"(?<!\w)(['\"])(?:(?!\1(?!\w)).){20,}\1(?!\w)", re.S)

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
    docs.extend(SKILL_ROOT / name for name in ROOT_RESOURCES if (SKILL_ROOT / name).is_file())
    return {doc.relative_to(SKILL_ROOT).as_posix() for doc in docs}

def _guard_in_skill(relative_path: str) -> str:
    resolved = (SKILL_ROOT / relative_path).resolve()
    resolved.relative_to(SKILL_ROOT)
    if resolved.suffix.lower() != ".md":
        raise ValueError(f"Only skill-local markdown resources are routable: {relative_path}")
    return resolved.relative_to(SKILL_ROOT).as_posix()

def _words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+(?:[-'][a-z0-9_]+)*", text.lower())

def _present(word: str, tokens: set[str]) -> bool:
    """A word also counts in a longer form, such as "servers" or "uploading"."""
    if word in tokens or word + "s" in tokens:
        return True
    return len(word) > 4 and any(token.startswith(word) for token in tokens)

def select_intents(request: str) -> list[str]:
    """Return the best intent, or every intent that shares the best score."""
    text = QUOTED.sub(" ", request.lower())
    for name in TOOL_NAMES:
        text = re.sub(rf"(?<![\w-]){re.escape(name)}(?![\w-])", " ", text)
    tokens = set(_words(text))
    scores = {}
    for intent, signal in INTENT_SIGNALS.items():
        # A keyword counts when all its words are in the request, in any order.
        sizes = [len(words) for words in map(_words, signal["keywords"])
                 if all(_present(word, tokens) for word in words)]
        if sizes:
            scores[intent] = signal["weight"] * max(sizes) + len(sizes)
    best = max(scores.values(), default=0)
    return [intent for intent in INTENT_SIGNALS if scores.get(intent) == best]

def route_resources(request: str) -> dict:
    intents = select_intents(request)
    if not intents:
        return {"load_level": "UNKNOWN_FALLBACK", "needs_disambiguation": True, "resources": [],
                "checklist": UNKNOWN_FALLBACK_CHECKLIST}
    inventory = discover_markdown_resources()
    loaded = []
    for relative_path in [DEFAULT_RESOURCE, *(path for intent in intents for path in RESOURCE_MAP[intent])]:
        guarded = _guard_in_skill(relative_path)
        if guarded in inventory and guarded not in loaded:
            load(guarded)
            loaded.append(guarded)
    return {"intents": intents, "resources": loaded}
```
