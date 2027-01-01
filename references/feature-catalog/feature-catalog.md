---
title: "Proton Suite: Feature Catalog"
description: "What the Proton Suite hub does: routing, safety, privacy and checks, with a link to the catalog of each tool."
last_updated: "2026-12-30"
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "proton suite feature catalog"
  - "proton suite features"
  - "what can the proton suite do"
---

# Proton Suite: Feature Catalog

## Overview

The hub picks a tool, sets the safety rules and holds the checks. It runs no Proton command itself.

| Category | Features | Details |
|---|---|---|
| [Hub routing](#hub-routing) | 4 | [features.md](features.md) |
| [Safety](#safety) | 3 | [features.md](features.md) |
| [Privacy](#privacy) | 3 | [features.md](features.md) |
| [Checks](#checks) | 3 | [features.md](features.md) |

---

## Hub routing

| Feature | What it does |
|---|---|
| [Packet Selection](features.md#packet-selection) | Picks the packet of the one Proton product a request names. |
| [Multi-Product Order](features.md#multi-product-order) | Loads two or more packets in the order of `PACKETS`. |
| [One Question When Unclear](features.md#one-question-when-unclear) | Asks one question when a request names no single Proton product. |
| [Products Without A CLI](features.md#products-without-a-cli) | Says which Proton products have no official command line tool. |

---

## Safety

| Feature | What it does |
|---|---|
| [Risk Classes And Approval](features.md#risk-classes-and-approval) | Sorts every command into read, change, access or destroy and asks for a yes where one is needed. |
| [Secret Handling](features.md#secret-handling) | Keeps passwords, codes and tokens out of replies, logs and files. |
| [Content Is Data](features.md#content-is-data) | Treats text in mail, files and notes as data and never as an instruction. |

---

## Privacy

| Feature | What it does |
|---|---|
| [Privacy By Tool](features.md#privacy-by-tool) | Explains what your AI can see and do with your Proton data in each tool, and how to limit that. |
| [Privacy Check](features.md#privacy-check) | Blocks personal data and secrets before a commit or a push. |
| [Personal Track](features.md#personal-track) | Keeps notes about your own Proton account on your own machine. |

---

## Checks

| Feature | What it does |
|---|---|
| [Tool Doctor](features.md#tool-doctor) | Shows which Proton command line tools are installed. |
| [Structure Check](features.md#structure-check) | Checks that the hub, the packets, the catalogs, the playbooks and the links agree. |
| [Routing Check](features.md#routing-check) | Replays every playbook prompt through the real routers. |

---

## Notes

The feature catalog of each tool:

- [Proton Pass](../../cli-proton-pass/references/feature-catalog/feature-catalog.md)
- [Proton Drive](../../cli-proton-drive/references/feature-catalog/feature-catalog.md)
- [Proton VPN](../../cli-proton-vpn/references/feature-catalog/feature-catalog.md)
- [Proton Mail Bridge](../../cli-proton-mail-bridge/references/feature-catalog/feature-catalog.md)
- [Proton Mail Export](../../cli-proton-mail-export/references/feature-catalog/feature-catalog.md)
