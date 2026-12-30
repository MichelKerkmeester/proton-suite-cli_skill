---
title: Proton Mail Export
description: Use the official Proton Mail Export CLI to back up a mailbox to EML files and restore its own backups with safe operator approval.
trigger_phrases:
  - "proton mail export"
  - "proton-mail-export-cli"
  - "backup proton mail"
  - "restore proton mail backup"
  - "export mailbox to eml"
version: 1.0.1.0
---

# Proton Mail Export

The official Proton command line tool for mailbox backups and restores. It backs up mail to EML files with JSON metadata and restores only its own backups.

---

## 1. OVERVIEW

`proton-mail-export-cli` backs up a Proton mailbox to a local folder. The backup has EML files and JSON metadata. The tool can restore that backup into the live Proton mailbox. The online support page is the [Proton Mail Export support page](https://proton.me/support/proton-mail-export-tool).

---

## 2. QUICK START

1. Download the official archive for macOS, Ubuntu or Windows from the support page.
2. Check the SHA-256 value against the official value from Proton.
3. Extract the archive and run `proton-mail-export-cli --help`.
4. Ask the agent for a backup or restore task. The operator types every sign-in secret at the prompt.

Read [install-and-auth.md](./references/install-and-auth.md) for install and sign-in. Read [export-workflows.md](./references/export-workflows.md) for complete tasks.

---

## 3. WHAT THE AGENT ASKS APPROVAL FOR

- **Backup**: the agent shows the exact command, account and backup folder and waits for a yes. A backup creates unencrypted EML files with JSON metadata. Store them only on encrypted storage with restricted access.
- **Restore**: the agent shows the exact command, backup folder and account and waits for a yes. Restore adds messages to the live mailbox and can duplicate messages.
- **Disk space prompt**: the agent shows the required and available space and waits for a new yes before continuing.

The agent never asks for or types a password, mailbox password or TOTP code. The operator types every secret at the prompt. The `-p`, `-m` and `-t` flags put a secret in shell history and the process list, so this packet never uses them.

---

## 4. GOOD TO KNOW

- The tool cannot pause and resume a backup. A Ctrl+C run must start again from the beginning.
- Restore takes only backups made by `proton-mail-export-cli`.
- The online support page lists no flags. The source has `-o`, `-d`, `-u`, `-k` and `-h`, plus secret flags that this packet forbids.
- The full flag list and exit codes are in [command-reference.md](./references/command-reference.md).
- Failure fixes and every source difference are in [troubleshooting.md](./references/troubleshooting.md).

---

## 5. RELATED RESOURCES

- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.
- [SKILL.md](./SKILL.md): packet contract and rules.
- [ROUTER.md](./ROUTER.md): intent routing.
- [command-reference.md](./references/command-reference.md)
- [install-and-auth.md](./references/install-and-auth.md)
- [export-workflows.md](./references/export-workflows.md)
- [troubleshooting.md](./references/troubleshooting.md)
- [safety-and-privacy.md](../shared/references/safety-and-privacy.md)
- [cli-landscape.md](../shared/references/cli-landscape.md)
