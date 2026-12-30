---
title: "Proton Pass Router"
description: "Router of cli-proton-pass: the intents, the pages each one loads and the question when nothing matches."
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

# Proton Pass CLI Router

Open this page after [`SKILL.md`](SKILL.md) and before any other page of this packet. It says which pages a request needs.

---

## 1. OVERVIEW

### Purpose

One request leads to one intent, and one intent loads only its own pages. The default page, `references/pass-workflows.md`, loads with every intent.

### Usage

1. Find the intent in the table below.
2. Load the pages of that row in the order they are listed.
3. No keyword fits? Read the first column and pick the row that fits by meaning.
4. Ask the fallback questions when no row fits either. Do not guess.

---

## 2. INTENT MODEL

| The request is about | Intent | Loads |
|---|---|---|
| An agent, bot or script gets its own limited access | `AGENT_ACCESS` | [pass-workflows](references/pass-workflows.md), [command-reference](references/command-reference.md), [install-and-auth](references/install-and-auth.md) |
| A secret goes into a script, file or program without being shown | `SECRET_USE` | [pass-workflows](references/pass-workflows.md), [command-reference](references/command-reference.md) |
| Finding, making, changing, moving or removing vaults and items | `VAULT_ITEMS` | [pass-workflows](references/pass-workflows.md), [command-reference](references/command-reference.md) |
| Another person gets or loses access | `SHARE_ACCESS` | [pass-workflows](references/pass-workflows.md), [command-reference](references/command-reference.md) |
| SSH keys and the SSH agent | `SSH_KEYS` | [pass-workflows](references/pass-workflows.md), [command-reference](references/command-reference.md) |
| A copy of all vaults outside Proton Pass | `EXPORT_BACKUP` | [pass-workflows](references/pass-workflows.md), [command-reference](references/command-reference.md) |
| Installing, updating, signing in and signing out | `INSTALL_AUTH` | [pass-workflows](references/pass-workflows.md), [install-and-auth](references/install-and-auth.md), [command-reference](references/command-reference.md) |
| What the tool and your AI can do, what the AI sees and how to prevent misuse and leaks | `PRIVACY` | [pass-workflows](references/pass-workflows.md), [PRIVACY](PRIVACY.md) |
| An error or a difference from the documentation | `TROUBLESHOOT` | [pass-workflows](references/pass-workflows.md), [troubleshooting](references/troubleshooting.md), [command-reference](references/command-reference.md) |
| One command, flag or small tool | `COMMAND_LOOKUP` | [pass-workflows](references/pass-workflows.md), [command-reference](references/command-reference.md) |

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
DEFAULT_RESOURCE = "references/pass-workflows.md"

INTENT_SIGNALS = {
    "AGENT_ACCESS": {
        "weight": 5,
        "keywords": [
            "agent", "assistant", "bot", "claude", "codex", "ai", "token", "agent token", "access token",
            "personal access token", "limited access", "expire", "for a week", "for a day",
        ],
    },
    "SECRET_USE": {
        "weight": 5,
        "keywords": [
            "inject", "secret", "secret reference", "without showing", "without printing", "without seeing",
            "unseen", "password script", "password into", "key into", "api key", "env file",
            "environment variable", "template", "config file", "deploy",
        ],
    },
    "VAULT_ITEMS": {
        "weight": 4,
        "keywords": [
            "vault", "item", "rename", "delete", "remove", "password", "note", "login", "entry", "username",
            "account for", "wifi", "credit card", "alias", "folder", "find", "look up", "new login",
            "create login", "save login", "store password", "trash", "move item", "attachment",
        ],
    },
    "SHARE_ACCESS": {
        "weight": 5,
        "keywords": [
            "share", "sharing", "invite", "invitation", "member", "can read", "can see", "let see",
            "give read", "read-only", "accountant", "partner", "family", "role", "viewer", "editor",
            "colleague", "transfer ownership", "new owner", "revoke", "remove access", "give access",
        ],
    },
    "SSH_KEYS": {
        "weight": 6,
        "keywords": [
            "ssh", "ssh key", "ssh agent", "ssh-agent", "git push", "private key",
        ],
    },
    "EXPORT_BACKUP": {
        "weight": 6,
        "keywords": [
            "export", "backup", "back up", "archive", "dump", "everything", "copy of everything",
            "copy of all",
        ],
    },
    "INSTALL_AUTH": {
        "weight": 6,
        "keywords": [
            "get on machine", "remove from this mac", "remove from this computer", "get rid of",
            "add to machine", "new laptop", "new computer", "new machine", "package", "ubuntu", "debian",
            "fedora", "install", "uninstall", "update the cli", "upgrade", "sign in", "sign out", "signed in",
            "signed out", "signing in", "log in", "log out", "logged in", "logout", "2fa", "two factor",
            "security key", "newest version", "update", "checksum", "verify the download", "where stored",
            "keychain", "cli login",
        ],
    },
    "PRIVACY": {
        "weight": 7,
        "keywords": [
            "privacy", "leak", "misuse", "abuse", "ai see", "ai do", "ai know", "agent see", "agent know",
            "claude see", "claude read", "train on", "used for training", "can ai read", "you see", "you read",
            "sent to ai", "anthropic", "openai", "is private", "are private", "sends to proton",
            "send to proton", "proton see", "proton read", "proton know", "data protection", "gdpr",
            "send telemetry", "sends telemetry", "collect telemetry", "statistics", "keep a record",
            "keep records", "log my", "who reads", "is encrypted", "are encrypted", "is safe", "are safe",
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
            "won't start", "cannot", "what went wrong", "keeps asking", "keyring", "docs differ",
        ],
    },
    "COMMAND_LOOKUP": {
        "weight": 4,
        "keywords": [
            "command", "flag", "option", "syntax", "exit code", "which command", "list of commands",
            "help page", "arguments", "totp", "one-time code", "generate password", "random password",
            "passphrase", "password strength",
        ],
    },
}

RESOURCE_MAP = {
    "AGENT_ACCESS": ["references/pass-workflows.md", "references/command-reference.md", "references/install-and-auth.md"],
    "SECRET_USE": ["references/pass-workflows.md", "references/command-reference.md"],
    "VAULT_ITEMS": ["references/pass-workflows.md", "references/command-reference.md"],
    "SHARE_ACCESS": ["references/pass-workflows.md", "references/command-reference.md"],
    "SSH_KEYS": ["references/pass-workflows.md", "references/command-reference.md"],
    "EXPORT_BACKUP": ["references/pass-workflows.md", "references/command-reference.md"],
    "INSTALL_AUTH": ["references/install-and-auth.md", "references/command-reference.md"],
    "PRIVACY": ["PRIVACY.md"],
    "TROUBLESHOOT": ["references/troubleshooting.md", "references/command-reference.md"],
    "COMMAND_LOOKUP": ["references/command-reference.md"],
}

# Names of the tool itself say nothing about the task, so they are left out before scoring.
TOOL_NAMES = ["proton pass cli", "proton pass", "pass-cli"]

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
