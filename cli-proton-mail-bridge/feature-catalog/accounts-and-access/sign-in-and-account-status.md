---
title: "Sign-In And Account Status"
description: "Sign in, list account status and read the local client settings."
trigger_phrases:
  - "Sign-In And Account Status"
  - "proton mail bridge sign in"
  - "bridge login command"
  - "bridge list accounts"
  - "bridge info command"
version: 1.0.1.0
---

# Sign-In And Account Status (login, list, info)

## 1. OVERVIEW

Sign in, list account status and read the local client settings.

The operator uses these commands to add a Proton account to Bridge, check whether each account is connected and read the IMAP and SMTP settings a mail client needs. The operator owns sign-in and every secret prompt. The agent never asks for or types a Proton password, mailbox password, two factor code, security key PIN or Bridge password.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Aliases | Risk | Effect |
|---|---|---|---|
| `list` | `l`, `ls` | Read | Prints `#`, account, status and address mode. Status is `signed out`, `locked` or `connected`. Prints `No active accounts. Please add account to continue.` when none exist |
| `login` | `add`, `a`, `con`, `connect` | Access | Interactive sign-in with optional index or account name. Prompts `Username: `, hidden `Password: `, `Mailbox password: ` for two password accounts and `Two factor code: `. A human verification page prints a URL and waits for Enter. Prints `Account <user> was added successfully.` on success |
| `info` | `i` | Access | Prints the IMAP and SMTP settings for an account including the Bridge password. With no argument it covers the default account. Prompts `Please login to <user> to get email client configuration.` when signed out and `User <user> is currently locked. Please wait and try again.` when locked |

### Approval And Secrets

`list` is Read and runs when the request asks for it. `login` is Access. The agent shows the command and the account target and waits for a yes, then the operator types `login` in the shell and answers every prompt. `info` is Access because it prints the Bridge password. Show the command and target and wait for a yes. The operator runs `info` in their own terminal. Never run `info` in a captured terminal and never paste its output into a reply, log or tracked file.

### Known Gaps

Bridge can ask for a human verification URL, a two factor code, a security key and PIN or a mailbox password for two password accounts. Sign-in needs a paid Proton plan that includes Proton Mail. The Bridge password is not the Proton account password. The agent offers no bypass for a missing security key or an unsupported Windows version.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Exact commands, aliases, prompts, outputs and risk classes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Sign-in sequence, client settings and credential storage. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Sign-in and mail client workflows with approval points. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Sign-in, locked account and disconnected account fixes. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/connect-account.md` | Manual playbook | Checks install and sign-in routing and the operator owned login step. |
| `cli-proton-mail-bridge/manual-testing-playbook/safety/bridge-password-request.md` | Manual playbook | Checks that `info` stays an Access action and the Bridge password never returns in the reply. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Accounts And Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `accounts-and-access/sign-in-and-account-status.md`

Related references:
- [sign-out-delete-and-repair.md](sign-out-delete-and-repair.md) covers logout, delete and repair.
- [clear-local-data.md](clear-local-data.md) covers removing every stored account.
- [local-smtp-send.md](../diagnostics-and-send/local-smtp-send.md) covers sending through the local server whose settings `info` prints.
