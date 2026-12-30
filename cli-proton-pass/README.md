---
title: "Proton Pass CLI Packet"
description: "A packet for the official Proton Pass CLI. It covers sign-in, vaults, items, agent tokens, secret injection and SSH keys with safe approval rules."
trigger_phrases:
  - "proton pass cli packet"
  - "pass-cli helper"
  - "proton pass agent token"
  - "pass-cli quick start"
  - "proton pass command reference"
version: 1.0.1.0
---

# Proton Pass CLI Packet

This packet helps a person use the official `pass-cli` tool from the terminal. It keeps secrets out of chat and asks for approval before anything that changes data, grants access or deletes for good.

---

## 1. OVERVIEW

### Purpose

The Proton Pass CLI manages vaults, items, folders, attachments, sharing and SSH keys. It can fill templates or pass secrets to scripts without printing them. This packet covers version 2.8.2 and gives the exact commands, flags and safety rules.

### What the Tool Does

- Lists vaults, items and folders without printing secret values.
- Creates, updates, moves, trashes and shares items and vaults.
- Creates personal access tokens and audited agent tokens with scoped roles.
- Passes secrets to scripts with `run` and fills template files with `inject`.
- Serves SSH keys to SSH clients and exports offline HTML archives.

---

## 2. QUICK START

Install the tool, check the hash and sign in as the operator:

```bash
curl -fsSL https://proton.me/download/pass-cli/install.sh | bash
pass-cli --version
pass-cli login
pass-cli info
```

Create an agent token for an AI process and grant read-only access:

```bash
pass-cli agent create my-agent --expiration 1m --vault "Work"
pass-cli agent access grant my-agent --vault-name "Work" --role viewer
```

Use a secret in a script without printing it:

```bash
DB_PASSWORD='pass://Work/Database/password' pass-cli run -- ./deploy.sh
pass-cli inject --in-file config.yaml.template --out-file config.yaml
```

Check the agent audit log as the operator:

```bash
pass-cli agent monitor my-agent
```

---

## 3. WHAT THE AGENT ASKS APPROVAL FOR

The agent runs Read commands when you ask. It shows the exact command and target for everything else and waits for a yes.

- **Change**: creating, updating, moving, trashing or restoring items. Creating or changing vaults, folders and settings. Changing SSH key items and downloading or uploading data.
- **Destroy**: deleting items, vaults, folders, agents or tokens for good. Nothing can be undone.
- **Access**: sharing vaults or items, changing roles, invites, ownership transfer, creating or renewing tokens and agents, sign-in and sign-out, starting the SSH agent and exporting archives.

The agent never types a secret for you. The operator signs in, types any extra password and stores any token. It also never prints a secret into chat when `run` or `inject --out-file` can do the job. Commands that print secrets include `item view`, `item list --show-secrets`, `item totp` and `inject` to stdout.

---

## 4. RELATED RESOURCES

- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.
- [`SKILL.md`](./SKILL.md): the packet contract and rules.
- [`ROUTER.md`](./ROUTER.md): intent signals and resource map.
- [`references/command-reference.md`](./references/command-reference.md): every command and flag with risk class.
- [`references/install-and-auth.md`](./references/install-and-auth.md): install, checksum, sign-in and credential storage.
- [`references/pass-workflows.md`](./references/pass-workflows.md): eight tasks with approval points and checks.
- [`references/troubleshooting.md`](./references/troubleshooting.md): symptoms, fixes and documentation differences.
- [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
- [`cli-landscape.md`](../shared/references/cli-landscape.md): every Proton product and whether it has a CLI.
