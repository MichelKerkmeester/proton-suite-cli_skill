---
title: "cli-proton-pass: Feature Catalog"
description: "Feature inventory of the Proton Pass command line packet: agent and personal access tokens, secret injection, vaults, items, sharing, SSH keys, tools, archive export, sign-in, settings and account reports."
trigger_phrases:
  - "proton pass"
  - "proton pass cli"
  - "pass-cli"
  - "feature catalog"
version: 1.0.0.0
---

# cli-proton-pass: Feature Catalog

This catalog is the current feature inventory for the `cli-proton-pass` packet. The root lists each capability group with a short summary, and each entry links to a per-feature file that carries the exact commands, risk classes, approval points, source files and validation anchors.

---

## 1. OVERVIEW

Use this catalog to find what the Proton Pass command line packet covers today and where each capability is documented. The packet drives the official `pass-cli` binary at version 2.8.2. Every Change, Destroy and Access command stops for a yes on the exact target before it runs. The sections below follow the command families in the packet reference.

---

## 2. AGENT ACCESS

### Agent tokens and audit

#### Description

Create, list, renew, delete and monitor Proton Pass agent tokens and grant or revoke their vault and item access.

#### Current Reality

Agent commands cover the token lifecycle and its audit trail. `pass-cli agent create` and `pass-cli agent renew` are Access because they print a token once. `pass-cli agent delete` is Destroy. `pass-cli agent monitor` and `pass-cli agent list` are Read. Audited agent commands need `PROTON_PASS_AGENT_REASON`, which the docs list and binary help does not.

#### Source Files

See [`agent-access/agent-tokens.md`](agent-access/agent-tokens.md) for full implementation and test file listings.

---

### Personal access tokens

#### Description

Create, list, renew, delete and grant vault or item access for Proton Pass personal access tokens.

#### Current Reality

Personal access tokens use the long `personal-access-token` command name and long flag names in binary help. Creation and renewal print the token string once per docs. Deletion is Destroy. Grant and revoke are Access. The docs also call the namespace `pat` and name shorter flags that binary help does not list.

#### Source Files

See [`agent-access/personal-access-tokens.md`](agent-access/personal-access-tokens.md) for full implementation and test file listings.

---

## 3. SECRETS

### Secret injection and script runs

#### Description

Pass Proton Pass secret references to a template or a child process with inject and run while keeping values out of the conversation.

#### Current Reality

`pass-cli inject` fills `{{ pass://... }}` references in a template and `pass-cli run` resolves references in environment variables for a child process. Both are Access. `run` masks secret values in child output by default and `inject --out-file` writes to a file with mode `0600` by default. Printing a secret to stdout is Access and needs a yes.

#### Source Files

See [`secrets/secret-injection.md`](secrets/secret-injection.md) for full implementation and test file listings.

---

## 4. VAULTS AND ITEMS

### Vault lifecycle

#### Description

List, create, rename and permanently delete Proton Pass vaults.

#### Current Reality

`pass-cli vault list` is Read and shows vaults with share IDs. Create and update are Change. Delete is Destroy and removes the vault with all its items, with no undo per docs. Vault selectors are `--share-id` or `--vault-name`, and a default vault setting also exists.

#### Source Files

See [`vaults-and-items/vaults.md`](vaults-and-items/vaults.md) for full implementation and test file listings.

---

### Vault sharing and invites

#### Description

Share vaults, manage vault members, transfer vault ownership and handle pending invites.

#### Current Reality

Sharing a vault, changing or removing a member, transferring ownership and accepting or rejecting an invite are Access. Listing members, shares and invites is Read. The docs say choose one recipient among email, group ID and group name. Invite commands take a positional invite ID in binary help, not the documented `--invite-token` flag.

#### Source Files

See [`vaults-and-items/vault-sharing-and-invites.md`](vaults-and-items/vault-sharing-and-invites.md) for full implementation and test file listings.

---

### Item creation

#### Description

Create Proton Pass logins, notes, cards, WiFi entries, custom items and identities in a vault or folder.

#### Current Reality

Item creation is Change for every variant. Logins, notes, cards and WiFi entries take typed flags, while custom items and identities are created from a JSON template. Several flags accept secret values on the command line, so a template file or stdin is preferred where the command supports it. Title is required unless a template is used per docs.

#### Source Files

See [`vaults-and-items/item-creation.md`](vaults-and-items/item-creation.md) for full implementation and test file listings.

---

### Item management

#### Description

List, view, update, move, trash, restore, delete and read one-time codes for Proton Pass items and create email aliases.

#### Current Reality

Listing items, viewing an item, reading a TOTP code and listing with secrets are Read or Access depending on secret exposure. Update, move, trash, untrash and alias creation are Change. Permanent delete is Destroy with no undo per docs. `pass-cli run` and `pass-cli inject` are preferred over `item view` when a program needs a value.

#### Source Files

See [`vaults-and-items/item-management.md`](vaults-and-items/item-management.md) for full implementation and test file listings.

---

### Item sharing and attachments

#### Description

Share items, manage item members and list, download or upload item attachments.

#### Current Reality

Item share, member role changes, member removal and attachment download are Access. Attachment upload is Change. Listing members and attachments is Read. Attachment download requires an output path in binary help and its content may hold secrets.

#### Source Files

See [`vaults-and-items/item-sharing-and-attachments.md`](vaults-and-items/item-sharing-and-attachments.md) for full implementation and test file listings.

---

### Folders

#### Description

List, create, rename, move and delete folders inside a Proton Pass vault.

#### Current Reality

Folder list is Read. Create, update and move are Change. Delete is Destroy. Folder IDs are scoped to one vault and are case-sensitive per docs. The docs do not say what happens to items inside a deleted folder, so the operator confirms the folder is empty first.

#### Source Files

See [`vaults-and-items/folders.md`](vaults-and-items/folders.md) for full implementation and test file listings.

---

## 5. SSH KEYS

### SSH keys and agent

#### Description

Generate or import SSH keys into Proton Pass and serve, load, debug or daemonize them for SSH clients.

#### Current Reality

SSH key generation and import are Change. Starting or loading the SSH agent and starting its daemon are Access because they serve private keys. `pass-cli ssh-agent debug` and daemon status are Read. Daemon stop is Change. The binary default refresh interval is 30 seconds, while the docs text says hourly.

#### Source Files

See [`ssh-keys/ssh-keys-and-agent.md`](ssh-keys/ssh-keys-and-agent.md) for full implementation and test file listings.

---

## 6. TOOLS

### Password and TOTP tools

#### Description

Generate random passwords and passphrases, score a password and generate TOTP codes.

#### Current Reality

Every command in this group is Access because it prints a generated secret or takes a secret on the command line. `password generate random` has a default length of 16 in binary help. `password score` and `totp generate` take a value on the command line, so the value stays out of chat and shell history where possible.

#### Source Files

See [`tools/password-and-totp-tools.md`](tools/password-and-totp-tools.md) for full implementation and test file listings.

---

## 7. EXPORT

### Archive export

#### Description

Write a Proton Pass vault archive to a file with optional attachments and password encryption.

#### Current Reality

`pass-cli export archive` is Access because it writes decrypted vault data to a file. Without `--encrypt` the docs say the archive is not protected. With `--encrypt` it uses AES-256-GCM and Argon2id, and `--password-env` names the environment variable that holds the password. The default output name is `proton-pass-archive.html`.

#### Source Files

See [`export/archive-export.md`](export/archive-export.md) for full implementation and test file listings.

---

## 8. INSTALL AND AUTH

### Sign-in and session lock

#### Description

Sign in to the Proton Pass CLI, check session information, sign out and lock or unlock the session.

#### Current Reality

`pass-cli login` and `pass-cli logout` are Access. `pass-cli info` is Read. Session create-lock, lock, unlock and remove-lock are Change and prompt for a lock code. Web login prints a URL that the operator completes in a browser. The docs say personal access token and agent sessions last 2 hours and cannot use a session lock.

#### Source Files

See [`install-and-auth/sign-in-and-session.md`](install-and-auth/sign-in-and-session.md) for full implementation and test file listings.

---

### Settings, updates and account reports

#### Description

View and change Proton Pass CLI settings, check for updates, show support help and list organization and user reports.

#### Current Reality

Settings view is Read. Settings set and unset are Change. `pass-cli update` is Change and only manual installs support it per docs. Organization group list, organization generate-user-report, user info and user generate-report are Read. `user generate-report` is deprecated in help and points to `organization generate-user-report`. Every command accepts `-h, --help` and the top level accepts `-V, --version` and `pass-cli help`.

#### Source Files

See [`install-and-auth/settings-updates-and-account.md`](install-and-auth/settings-updates-and-account.md) for full implementation and test file listings.

---

## 9. PRIVACY

### Privacy and data protection

#### Description

Explains what Proton can see when you use Proton Pass, what stays on your computer and what the tool reports.

#### Current Reality

A privacy question loads the privacy page of this packet. It tells apart what Proton promises in its policy and what the source code shows.

#### Source Files

See [`privacy/privacy-and-data-protection.md`](privacy/privacy-and-data-protection.md) for the full behaviour and its sources.
