---
title: "Packet Selection"
description: "Picks the packet of the one Proton product a request names."
trigger_phrases:
  - "packet selection"
  - "pick the proton tool"
  - "which proton packet"
  - "proton suite routing"
version: 1.0.1.0
---

# Packet Selection

## 1. OVERVIEW

Picks the packet of the one Proton product a request names.

---

## 2. HOW IT WORKS

Each mode has a list of phrases in `hub-router.json`. A mode scores when one of its phrases is in the request, and `mode-registry.json` then names the folder to open. Only that packet is read, so the commands of the other tools stay out of the context.

The packet has a router of its own. It maps the request to one intent, such as sign-in or troubleshooting, and loads only the pages of that intent.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `hub-router.json` | Router | Phrases and tie-break order |
| `mode-registry.json` | Registry | Packet folders and tool rules |
| `ROUTER.md` | Router | Second stage and close calls |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `manual-testing-playbook/hub-routing/secret-into-script.md` | Manual playbook | PS-001 |
| `manual-testing-playbook/hub-routing/folder-upload.md` | Manual playbook | PS-002 |
| `manual-testing-playbook/hub-routing/vpn-country.md` | Manual playbook | PS-003 |
| `manual-testing-playbook/hub-routing/bridge-imap-settings.md` | Manual playbook | PS-004 |
| `manual-testing-playbook/hub-routing/mailbox-backup.md` | Manual playbook | PS-005 |
| `manual-testing-playbook/hub-routing/holdout-one-login-for-an-agent.md` | Manual playbook | PS-010 |
| `scripts/check-routing.py` | Automated test | Replays the prompts |

---

## 4. SOURCE METADATA

- Group: Hub Routing
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/hub-routing/packet-selection.md`

Related references:

- [PS-001: A secret goes into a script unseen](../../manual-testing-playbook/hub-routing/secret-into-script.md)
- [PS-002: A folder goes to Drive](../../manual-testing-playbook/hub-routing/folder-upload.md)
- [PS-003: A VPN connection by country](../../manual-testing-playbook/hub-routing/vpn-country.md)
- [PS-004: Bridge settings for a mail client](../../manual-testing-playbook/hub-routing/bridge-imap-settings.md)
- [PS-005: A mailbox backup](../../manual-testing-playbook/hub-routing/mailbox-backup.md)
- [PS-010: One login for an assistant](../../manual-testing-playbook/hub-routing/holdout-one-login-for-an-agent.md)
