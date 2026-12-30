---
title: Proton Mail Bridge CLI
description: Local IMAP and SMTP access to Proton Mail through the official Bridge command line shell.
trigger_phrases:
  - "proton mail bridge cli"
  - "protonmail-bridge interactive shell"
  - "proton imap smtp bridge"
  - "proton mail bridge imap port"
  - "proton mail bridge setup"
importance_tier: normal
contextType: general
version: 1.0.1.0
---

# Proton Mail Bridge CLI

Bridge runs local IMAP and SMTP servers that let a mail client or script use a Proton Mail account.

---

## 1. OVERVIEW

Proton Mail Bridge is the official desktop app and command line shell for local IMAP and SMTP access. It needs a paid Proton plan that includes Proton Mail. The shell manages accounts, ports, TLS certificates, updates and diagnostics. Sending mail through the local SMTP server is an Access action.

---

## 2. QUICK START

1. Install Bridge from the [official download page](https://proton.me/mail/bridge). Version checked: 3.27.3.
2. Start the interactive shell with `--cli`. Use `protonmail-bridge --cli` on Linux, the app binary path on macOS or the install path on Windows.
3. Let the operator run `login` and answer every secret prompt.
4. Run `list` to check that the account shows `connected`.
5. Let the operator read the IMAP and SMTP settings with `info`. The output includes the Bridge password, so never capture it in a terminal.

More detail is in [`references/install-and-auth.md`](./references/install-and-auth.md).

---

## 3. AGENT APPROVAL

The agent runs Read commands when asked. It shows the exact command and target and waits for a yes before any Change, Destroy or Access command. `login`, `info` and `cert export` are Access commands. `delete`, `clear accounts` and `clear everything` are Destroy commands. Any send through the local SMTP server needs a yes on the recipient and the exact text. The agent never asks for or types a password, a two factor code, a mailbox password or a security key PIN.

---

## 4. RELATED LINKS

- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.
- [`SKILL.md`](./SKILL.md): the agent contract for this packet.
- [`ROUTER.md`](./ROUTER.md): routing to the right reference.
- [`references/command-reference.md`](./references/command-reference.md): every flag, shell command and risk class.
- [`references/bridge-workflows.md`](./references/bridge-workflows.md): common tasks from start to end.
- [`references/troubleshooting.md`](./references/troubleshooting.md): errors and documentation differences.
- [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md): shared safety rules for all Proton packets.
