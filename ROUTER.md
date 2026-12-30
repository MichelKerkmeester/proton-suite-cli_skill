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

- **The hub picks the packet.** Section 3 holds the phrases of each Proton product and the folder of its packet.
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

This block is the only place that holds the phrases. The order of `PACKETS` is the order of the work when a request names two products.

```python
# Nothing is loaded before a product is named.
DEFAULT_RESOURCE = []

# Connection, secret and mail come before storage.
PACKETS = {
    "VPN": "cli-proton-vpn",
    "PASS": "cli-proton-pass",
    "MAIL_BRIDGE": "cli-proton-mail-bridge",
    "MAIL_EXPORT": "cli-proton-mail-export",
    "DRIVE": "cli-proton-drive",
}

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

1. Leave out quoted text, then look for the phrases of section 3 in the request.
2. One product: load the packet that `PACKETS` names.
3. Two or more products: load their packets in the order of `PACKETS`.
4. No product: ask one question and load no packet. There is no default.
5. The packet's own `ROUTER.md` picks the pages. Install and troubleshooting pages load only when the request needs them.

`scripts/check-routing.py` replays every playbook prompt through these rules and through the router of the packet.

### When Nothing Fits

Ask for what is missing:

- The Proton product: Pass, Drive, VPN, Mail Bridge or Mail Export.
- Whether the request only reads, changes something or deletes something.
- The vault, path, server or account address it is about, and never a password or token.
