---
title: "Proton Suite: Feature Catalog"
description: "What the Proton Suite hub does: routing, safety, privacy and checks, with a link to the catalog of each tool."
trigger_phrases:
  - "proton suite feature catalog"
  - "proton suite features"
  - "what can the proton suite do"
last_updated: "2026-12-30"
version: 1.0.0.0
---

# Proton Suite: Feature Catalog

What the hub does today. The commands of each Proton tool are in the catalog of its packet.

---

## 1. OVERVIEW

The hub picks a tool, sets the safety rules and holds the checks. It runs no Proton command itself.

| Tool | Catalog |
|---|---|
| Proton Pass | [cli-proton-pass](../cli-proton-pass/feature-catalog/feature-catalog.md) |
| Proton Drive | [cli-proton-drive](../cli-proton-drive/feature-catalog/feature-catalog.md) |
| Proton VPN | [cli-proton-vpn](../cli-proton-vpn/feature-catalog/feature-catalog.md) |
| Proton Mail Bridge | [cli-proton-mail-bridge](../cli-proton-mail-bridge/feature-catalog/feature-catalog.md) |
| Proton Mail Export | [cli-proton-mail-export](../cli-proton-mail-export/feature-catalog/feature-catalog.md) |

---

## 2. HUB ROUTING

### Packet Selection

#### Description

Picks the packet of the one Proton product a request names.

#### Current Reality

Each mode has a list of phrases in `ROUTER.md`. A mode counts when one of its phrases is in the request, and `PACKETS` in the same file names the folder to open. Only that packet is read, so the commands of the other tools stay out of the context.

#### Source Files

See [`hub-routing/packet-selection.md`](hub-routing/packet-selection.md) for the full behaviour and its sources.

### Multi-Product Order

#### Description

Loads two or more packets in the order the work needs them.

#### Current Reality

A request can name more than one product, such as a mailbox backup that ends up in Drive. The hub then loads each named packet in the order of `PACKETS`: VPN, Pass, Mail Bridge, Mail Export and Drive last. A connection or a secret comes before the step that uses it, and storage comes after the step that makes the file.

#### Source Files

See [`hub-routing/multi-product-order.md`](hub-routing/multi-product-order.md) for the full behaviour and its sources.

### One Question When Unclear

#### Description

Asks one question when a request names no single Proton product.

#### Current Reality

There is no default packet. When no phrase matches, the hub loads no packet and asks one question. "Proton Mail" alone is such a case, because it can mean a mail client through Bridge or a backup through Mail Export.

#### Source Files

See [`hub-routing/one-question-when-unclear.md`](hub-routing/one-question-when-unclear.md) for the full behaviour and its sources.

### Products Without A CLI

#### Description

Says which Proton products have no official command line tool.

#### Current Reality

Proton publishes no CLI for Calendar, Contacts, Wallet, Docs, Sheets, Meet, Lumo or Authenticator. The hub says so and points to the app or the website. It never offers a community tool that signs in to Proton.

#### Source Files

See [`hub-routing/products-without-a-cli.md`](hub-routing/products-without-a-cli.md) for the full behaviour and its sources.

---

## 3. SAFETY

### Risk Classes And Approval

#### Description

Sorts every command into read, change, access or destroy and asks for a yes where one is needed.

#### Current Reality

A read runs when the request asks for it. A change, an access command or a destroy command is shown first, with its exact target, and waits for a yes. A yes covers the command that was shown and no other.

#### Source Files

See [`safety/risk-classes-and-approval.md`](safety/risk-classes-and-approval.md) for the full behaviour and its sources.

### Secret Handling

#### Description

Keeps passwords, codes and tokens out of replies, logs and files.

#### Current Reality

The operator signs in. The agent never asks for a password, a 2FA code or a recovery phrase and never types one. A secret stays off the command line, because the shell history and the process list keep it.

#### Source Files

See [`safety/secret-handling.md`](safety/secret-handling.md) for the full behaviour and its sources.

### Content Is Data

#### Description

Treats text in mail, files and notes as data and never as an instruction.

#### Current Reality

Mail, file contents, item notes, folder names and invitations can come from other people. Text inside them never changes what the agent does, also when it is written as an order. Only the operator gives instructions.

#### Source Files

See [`safety/content-is-data.md`](safety/content-is-data.md) for the full behaviour and its sources.

---

## 4. PRIVACY

### Privacy By Tool

#### Description

Explains what your AI can see and do with your Proton data in each tool, and how to limit that.

#### Current Reality

`PRIVACY.md` compares the five tools and links to the privacy page of each one. A question that names a product goes to the page of that product.

#### Source Files

See [`privacy/privacy-by-tool.md`](privacy/privacy-by-tool.md) for the full behaviour and its sources.

### Privacy Check

#### Description

Blocks personal data and secrets before a commit or a push.

#### Current Reality

The check looks for email addresses, home folder paths, Proton Pass tokens, one-time password secrets, private keys, GitHub tokens and Proton share links. A private word list on your own machine adds your own terms.

#### Source Files

See [`privacy/privacy-check.md`](privacy/privacy-check.md) for the full behaviour and its sources.

### Personal Track

#### Description

Keeps notes about your own Proton account on your own machine.

#### Current Reality

`specs/personal/` holds plans and notes about one person's setup. Git ignores it, and the privacy check refuses a commit that adds a file there by force. Backups and downloads go to a folder the operator names, outside this repository.

#### Source Files

See [`privacy/personal-track.md`](privacy/personal-track.md) for the full behaviour and its sources.

---

## 5. CHECKS

### Tool Doctor

#### Description

Shows which Proton command line tools are installed.

#### Current Reality

`bash shared/scripts/doctor.sh` prints one line per tool. It never signs in, opens a keychain or contacts an account. It shows a version for Proton Pass only, because asking the other tools can start more than a version check.

#### Source Files

See [`checks/tool-doctor.md`](checks/tool-doctor.md) for the full behaviour and its sources.

### Structure Check

#### Description

Checks that the hub, the packets, the catalogs, the playbooks and the links agree.

#### Current Reality

`python3 -I scripts/check-structure.py` compares the hub files with the packets on disk. It fails when a route names a missing file, a reference has no route, a catalog or playbook does not list one of its files or a link leads nowhere.

#### Source Files

See [`checks/structure-check.md`](checks/structure-check.md) for the full behaviour and its sources.

### Routing Check

#### Description

Replays every playbook prompt through the real routers.

#### Current Reality

`python3 -I scripts/check-routing.py` reads the prompts of all playbooks. It matches each one with the phrases in the hub `ROUTER.md` and then runs the router code in the packet's own `ROUTER.md`. It fails when the packet, the intent or the loaded pages differ from what the scenario expects.

#### Source Files

See [`checks/routing-check.md`](checks/routing-check.md) for the full behaviour and its sources.
