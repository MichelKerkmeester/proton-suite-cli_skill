---
title: "Ports And Transport Security"
description: "Change the local IMAP and SMTP ports and switch their transport security."
trigger_phrases:
  - "Ports And Transport Security"
  - "change the bridge imap port"
  - "change the bridge smtp port"
  - "bridge imap security starttls"
  - "bridge smtp ssl"
version: 1.0.0.0
---

# Ports And Transport Security (change imap-port, change smtp-port, change imap-security, change smtp-security)

## 1. OVERVIEW

Change the local IMAP and SMTP ports and switch their transport security.

The operator uses these commands when a mail client cannot reach the default port or when the client needs `SSL` instead of `STARTTLS`. Each command is a Change action and waits for a yes on the exact server and target. A yes for one server does not cover the other.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Aliases | Risk | Effect and prompt |
|---|---|---|---|
| `change imap-port` | none | Change | Prompts `Set IMAP port (current <port>): `. Rejects a non-number, a value outside 0 to 65535 and an occupied port |
| `change smtp-port` | none | Change | Prompts `Set SMTP port (current <port>): `. Uses the same checks |
| `change imap-security` | `ssl-imap`, `starttls-imap` | Change | Toggles IMAP between `STARTTLS` and `SSL`. Asks `Are you sure you want to change IMAP setting to "<value>"?` |
| `change smtp-security` | `ssl-smtp`, `starttls-smtp` | Change | Toggles SMTP between `STARTTLS` and `SSL`. Asks `Are you sure you want to change SMTP setting to "<value>"?` |

### Defaults

From `types_settings.go` and `internal/frontend/cli/accounts.go` the IMAP port is the first free port from 1143 and the SMTP port is the first free port from 1025 while skipping the chosen IMAP port. `IMAPSSL` and `SMTPSSL` start as false, so `info` shows `STARTTLS` for both servers until the operator changes it. Bridge chooses the first free port only at first start. A chosen port replaces that default.

### Approval And Gaps

Show the exact command and the target port or security value and wait for a yes before the command runs. Ask the operator which port they want and why, check that it is between 0 and 65535 and is free. A different port needs a new yes. A yes for one server does not cover the other. Bridge prints `Port <number> is occupied by another process.` for a busy port and `Input <value> is not a valid port number.` for a bad value. `failed to get new port` appears when the prompt runs out of attempts or gets an empty value. The operator runs `info` to read the new value, and that read is a separate Access action.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Change commands, prompts, default ports and risk classes. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Port change workflow with approval points and result checks. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Port occupied, invalid input and wrong client port fixes. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/change-local-port.md` | Manual playbook | Checks that a busy port request proposes the port change command and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Server And Client Settings
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `server-and-client-settings/ports-and-transport-security.md`

Related references:
- [account-mode-and-cache-location.md](account-mode-and-cache-location.md) covers account mode and cache folder changes.
- [tls-certificates.md](tls-certificates.md) covers the certificate a mail client trusts for these ports.
- [sign-in-and-account-status.md](../accounts-and-access/sign-in-and-account-status.md) covers `info` which prints the active settings.
