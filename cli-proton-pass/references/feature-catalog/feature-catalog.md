---
title: "cli-proton-pass: Feature Catalog"
description: "Feature inventory of the Proton Pass command line packet: agent and personal access tokens, secret injection, vaults, items, sharing, SSH keys, tools, archive export, sign-in, settings and account reports."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "proton pass"
  - "proton pass cli"
  - "pass-cli"
  - "feature catalog"
  - "Secret injection and script runs"
  - "proton pass inject"
  - "proton pass run"
  - "pass-cli inject"
  - "SSH keys and agent"
  - "proton pass ssh agent"
  - "ssh-agent"
  - "pass-cli ssh-agent"
  - "Password and TOTP tools"
  - "proton pass totp"
  - "pass-cli password generate"
  - "password score"
  - "Archive export"
  - "export proton pass"
  - "pass-cli export archive"
  - "proton pass archive"
  - "privacy and data protection"
  - "proton pass privacy"
  - "proton pass ai access"
  - "what can the ai see"
---

# cli-proton-pass: Feature Catalog

## Overview

This packet manages vaults, items, sharing, SSH keys, tools and exports for a Proton Pass account from the command line. The account owner or an AI agent uses it to work with Proton Pass data.

| Category | Features | Details |
|---|---|---|
| [Agent access](#agent-access) | 2 | [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md) |
| [Secrets](#secrets) | 1 | [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md) |
| [Vaults and items](#vaults-and-items) | 6 | [features--vaults-and-items.md](features--vaults-and-items.md) |
| [SSH keys](#ssh-keys) | 1 | [features--vaults-and-items.md](features--vaults-and-items.md) |
| [Tools](#tools) | 1 | [features--vaults-and-items.md](features--vaults-and-items.md) |
| [Export](#export) | 1 | [features--vaults-and-items.md](features--vaults-and-items.md) |
| [Install and auth](#install-and-auth) | 2 | [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md) |
| [Privacy](#privacy) | 1 | [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md) |

---

## Agent access

| Feature | What it does |
|---|---|
| [Agent tokens and audit](features--install-auth-and-agent-access.md#agent-tokens-and-audit) | Create, list, renew, delete and monitor agent tokens and grant or revoke their vault and item access. |
| [Personal access tokens](features--install-auth-and-agent-access.md#personal-access-tokens) | Create, list, renew, delete and grant vault or item access for personal access tokens. |

---

## Secrets

| Feature | What it does |
|---|---|
| [Secret injection and script runs](features--install-auth-and-agent-access.md#secret-injection-and-script-runs) | Pass secret references to a template or a child process with inject and run while keeping values out of the conversation. |

---

## Vaults and items

| Feature | What it does |
|---|---|
| [Vault lifecycle](features--vaults-and-items.md#vault-lifecycle) | List, create, rename and permanently delete Proton Pass vaults. |
| [Vault sharing and invites](features--vaults-and-items.md#vault-sharing-and-invites) | Share a vault, manage its members, transfer ownership and accept or reject invites. |
| [Item creation](features--vaults-and-items.md#item-creation) | Create logins, notes, cards, WiFi entries, custom items and identities in a vault or folder. |
| [Item management](features--vaults-and-items.md#item-management) | List, view, update, move, trash, restore and delete items, read one-time codes and create email aliases. |
| [Item sharing and attachments](features--vaults-and-items.md#item-sharing-and-attachments) | Share items, manage item members and list, download or upload item attachments. |
| [Folders](features--vaults-and-items.md#folders) | List, create, rename, move and delete folders inside a Proton Pass vault. |

---

## SSH keys

| Feature | What it does |
|---|---|
| [SSH keys and agent](features--vaults-and-items.md#ssh-keys-and-agent) | Generate or import SSH keys into Proton Pass and serve them to SSH clients through the agent. |

---

## Tools

| Feature | What it does |
|---|---|
| [Password and TOTP tools](features--vaults-and-items.md#password-and-totp-tools) | Generate random passwords and passphrases, score a password and generate TOTP codes. |

---

## Export

| Feature | What it does |
|---|---|
| [Archive export](features--vaults-and-items.md#archive-export) | Write a vault archive to a file with optional attachments and password encryption. |

---

## Install and auth

| Feature | What it does |
|---|---|
| [Sign-in and session lock](features--install-auth-and-agent-access.md#sign-in-and-session-lock) | Sign in to the Proton Pass CLI, check the session, sign out and lock or unlock it with a lock code. |
| [Settings, updates and account reports](features--install-auth-and-agent-access.md#settings-updates-and-account-reports) | View and change CLI settings, check for updates, show support help and list organization and user reports. |

---

## Privacy

| Feature | What it does |
|---|---|
| [Privacy and data protection](features--install-auth-and-agent-access.md#privacy-and-data-protection) | Explains what your AI can see and do with your Proton Pass data and how to limit that. |

---

## Notes

- The packet drives the official `pass-cli` binary at version 2.8.2.
- Every Change, Destroy and Access command stops for a yes on the exact target before it runs.
