---
title: "Proton Suite Router"
description: "How a request finds its Proton packet: the phrases, the close calls, the order of two products and the question when nothing fits."
trigger_phrases:
  - "skilled-proton-suite smart routing"
  - "skilled-proton-suite surface router"
  - "skilled-proton-suite leaf routing"
importance_tier: normal
contextType: general
version: 1.0.0.0
router_state: active
skill_pointer: SKILL.md
---

# Proton Suite Router

Open this page to pick the packet, before you open any packet file.

---

## 1. OVERVIEW

Routing runs in two stages, and each stage has one owner.

- **The hub picks the packet.** [`hub-router.json`](hub-router.json) holds the phrases of each Proton product and [`mode-registry.json`](mode-registry.json) names the folder.
- **The packet picks the page.** Each packet's own `ROUTER.md` maps the request to one intent and loads only the references of that intent.

The map in section 3 names the two pages a packet needs most. Use it when a runtime reads this file only. When you can open the packet's `ROUTER.md`, follow that instead, because it is more precise.

---

## 2. INTENT MODEL

| The request is about | Packet | Phrases that decide |
|---|---|---|
| Passwords, vaults, secrets, SSH keys, agent tokens | `cli-proton-pass` | Proton Pass, `pass-cli`, `pass://` |
| Files, folders, photos, share links | `cli-proton-drive` | Proton Drive, `proton-drive` |
| A VPN connection or VPN setting | `cli-proton-vpn` | Proton VPN, `protonvpn`, NetShield, Secure Core |
| A mail client or script that reads or sends mail | `cli-proton-mail-bridge` | Bridge, IMAP, SMTP |
| A copy of a mailbox, or putting that copy back | `cli-proton-mail-export` | Mail Export, backup, EML |

### Close Calls

- **Quoted text** from a mail, a file or a note never picks a packet. Only the operator's own words do.
- **"Proton Mail" alone** picks nothing. Ask whether it is for a mail client, which is Bridge, or for a backup, which is Mail Export.
- **Two products** load two packets in the order the work needs. A mailbox backup that ends up in Drive starts with Mail Export.
- **"Export" with Proton Pass or Drive** stays with that product. Mail Export handles mail only.
- **A privacy question without a product** loads no packet. Answer it from [`PRIVACY.md`](PRIVACY.md). With a product, the packet opens its own `PRIVACY.md`.
- **A VPN of another provider** is not for this hub, and neither is a password manager other than Proton Pass.
- **Calendar, Contacts, Wallet, Docs, Sheets, Meet, Lumo or Authenticator** have no CLI. Say so from [`cli-landscape.md`](shared/references/cli-landscape.md) and load no packet.

---

## 3. MACHINE-READABLE ROUTER

The phrases equal the ones in `hub-router.json`, and `scripts/check-structure.py` fails when they differ.

```python
# Nothing is loaded before a product is named.
DEFAULT_RESOURCE = []

INTENT_SIGNALS = {
    "VPN": {"weight": 4, "keywords": ["cli-proton-vpn", "proton vpn", "proton vpn cli", "protonvpn", "vpn kill switch", "netshield", "secure core server", "vpn port forwarding", "vpn cli", "vpn connection", "proton server", "proton secure core", "proton kill switch", "proton vpn server", "proton vpn settings"]},
    "PASS": {"weight": 4, "keywords": ["cli-proton-pass", "proton pass", "proton pass cli", "pass-cli", "pass vault", "secret reference", "pass:// reference", "proton pass agent token", "proton pass ssh agent", "inject secrets from proton pass", "proton pass vault", "proton pass secret", "proton pass inject", "proton pass run", "proton pass login", "proton vault", "proton pass item", "proton pass token"]},
    "MAIL_BRIDGE": {"weight": 4, "keywords": ["cli-proton-mail-bridge", "proton mail bridge", "proton bridge", "protonmail-bridge", "bridge cli", "proton imap", "proton smtp", "bridge imap port", "mail bridge", "proton mail client", "proton mail in thunderbird", "proton mail in outlook", "proton mail in apple mail", "proton imap port", "send proton mail from a script"]},
    "MAIL_EXPORT": {"weight": 4, "keywords": ["cli-proton-mail-export", "proton mail export", "proton mail export tool", "proton-mail-export-cli", "back up proton mail", "restore proton mail backup", "export proton mail to eml", "backup proton mail", "export mailbox to eml", "proton mail export flags", "proton mail export login", "proton mailbox", "proton mail backup", "proton mail archive", "back up my proton mail", "backup my proton mail", "restore proton mail", "restore my proton mail", "proton emails to eml"]},
    "DRIVE": {"weight": 4, "keywords": ["cli-proton-drive", "proton drive", "proton drive cli", "proton-drive", "upload to proton drive", "download from proton drive", "proton drive share link", "proton drive takeout", "proton photos", "proton files", "proton folder", "proton storage", "proton drive link", "proton drive trash", "proton album"]},
}

RESOURCE_MAP = {
    "VPN": [
        "cli-proton-vpn/references/command-reference.md",
        "cli-proton-vpn/references/vpn-workflows.md",
    ],
    "PASS": [
        "cli-proton-pass/references/command-reference.md",
        "cli-proton-pass/references/pass-workflows.md",
    ],
    "MAIL_BRIDGE": [
        "cli-proton-mail-bridge/references/command-reference.md",
        "cli-proton-mail-bridge/references/bridge-workflows.md",
    ],
    "MAIL_EXPORT": [
        "cli-proton-mail-export/references/command-reference.md",
        "cli-proton-mail-export/references/export-workflows.md",
    ],
    "DRIVE": [
        "cli-proton-drive/references/command-reference.md",
        "cli-proton-drive/references/drive-workflows.md",
    ],
}

SHARED_CONTROL_RESOURCES = []
```

---

## 4. HOW TO READ THIS

- One product routes to one packet.
- Two products route to both, in `tieBreak` order.
- No product is the `defer` outcome: ask one question and load nothing else.
- Install and troubleshooting pages load inside the packet, only when the request needs them.

`scripts/check-routing.py` replays every playbook prompt through these rules and through the router of the packet.

---

## 5. MACHINE ROUTER

The routing prose that `SKILL.md` points at. It declares no map of its own: the block in section 3 stays the only one.

> **Compiled routing (default-on, flag-gated, additive).** Resolve the mode via the compiled router contract first:
> ```bash
> node .skilled/bin/compiled-route.cjs --hub skilled-proton-suite --prompt-file <task-file>
> ```
> Write the task to `<task-file>` with your file-write tool first. Never pass it through a heredoc, because a task line that matches the delimiter ends it and runs the lines after it as shell.
> Follow the returned decision: `route` (use its `targets`), `clarify`/`defer` (disambiguate), `reject` (refuse). On a `{"servingAuthority":"legacy"}` sentinel or any error, use the registry routing in SMART ROUTING. The front door self-gates on serving-authority. Set `SPECKIT_COMPILED_ROUTING=0` to force legacy routing fleet-wide. That variable is the explicit kill-switch.

This repository ships no compiled activation manifest, so the command returns the legacy sentinel and the registry routing below decides.

### Routing Rule

```text
read hub-router.json
  -> give a mode its weight when one of its phrases is in the request
  -> no mode: ask one question
  -> one mode: load that packet
  -> more modes: load the packets in tieBreak order
  -> read mode-registry.json for the packet folder and its tool rules
```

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
