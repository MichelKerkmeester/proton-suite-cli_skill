---
title: "Packet Boundaries and Unknown Requests"
description: "Declines requests outside Proton Drive and sends requests for another Proton tool to the suite hub."
trigger_phrases:
  - "Packet Boundaries and Unknown Requests"
  - "proton drive out of scope"
  - "proton-drive unknown request"
  - "proton drive not supported"
version: 1.0.1.0
---

# Packet Boundaries and Unknown Requests (suite hub and UNKNOWN_FALLBACK)

## 1. OVERVIEW

Declines requests outside Proton Drive and sends requests for another Proton tool to the suite hub.

The packet applies only to the published `proton-drive` binary. Requests for another Proton product or for work the CLI cannot do belong to the suite hub or need a different route.

---

## 2. HOW IT WORKS

### What the user gets

The packet sends Proton Pass, Proton VPN, Proton Mail Bridge and Proton Mail Export requests to the suite hub through `mode-registry.json`. It does not propose a `proton-drive` command for those requests.

The packet does not cover editing Proton Docs or Sheets. The Drive CLI skips Docs and Sheets on download and does not support them in takeout. Community tools that sign in to Proton with an account password stay out of scope. Work in a Drive app or on the website that the CLI cannot do also stays out of scope.

A request that matches no packet intent returns `UNKNOWN_FALLBACK` with a checklist instead of a silent default. The checklist asks the reader to confirm the task intent (commands, install and auth, workflow or troubleshooting), provide one concrete Proton Drive path, local path or command and confirm the verification command set before completion.

### Commands and risk

This boundary feature proposes no command of its own. Requests that belong to this packet route to the matching feature and its risk class. Out-of-scope requests route to the suite hub or stop with the checklist.

### Approval point

No approval point applies here because the boundary feature runs no command. Any command proposed after a valid route keeps the risk class and approval point of its own feature. A request for another Proton tool belongs to that packet's approval rules.

### Known gaps

The packet has no CLI for Proton Docs or Sheets. It does not wrap community tools that sign in with an account password. Some Drive app or website work may have no CLI route. A request that names no Proton product gets one question from the suite hub instead of a Drive command.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/SKILL.md` | Handler | When to use and when not to use the packet and the suite hub handoff |
| `cli-proton-drive/ROUTER.md` | Handler | Unknown match fallback and disambiguation checklist |
| `cli-proton-drive/references/command-reference.md` | Shared | Scope limits for Proton Docs and Sheets |
| `shared/references/safety-and-privacy.md` | Shared | Shared boundaries for published Proton tools and secrets |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/negative/proton-pass-vault-request.md` | Manual playbook | Negative control for a request that belongs to another Proton tool |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Routing
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `routing/packet-boundaries-and-unknown-requests.md`

Related references:
- [../sharing/sharing-and-invitations.md](../sharing/sharing-and-invitations.md) - sharing is in scope for Drive items
- [../filesystem/browse-and-organize.md](../filesystem/browse-and-organize.md) - Drive paths for in-scope requests
