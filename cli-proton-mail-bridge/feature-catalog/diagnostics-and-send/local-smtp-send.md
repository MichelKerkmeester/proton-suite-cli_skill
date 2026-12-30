---
title: "Local SMTP Send"
description: "Send mail through the local SMTP server with operator approval."
trigger_phrases:
  - "Local SMTP Send"
  - "send mail through bridge"
  - "bridge smtp send"
  - "proton mail bridge send"
  - "local smtp server send"
version: 1.0.0.0
---

# Local SMTP Send (local SMTP server)

## 1. OVERVIEW

Send mail through the local SMTP server with operator approval.

The operator uses the local SMTP server to send mail from a mail client or script. Bridge has no send command in the interactive shell. Any send through that server is an Access action because it sends mail to a recipient with the operator text.

---

## 2. HOW IT WORKS

### What You Get

Bridge exposes a local SMTP server for a mail client or script. The operator reads the server address, port, username, Bridge password and security value from `info` and configures the client or script. Sending through that server is the Access action.

### Approval And Safety

There is no shell send command. Before any send through the local SMTP server, show the recipient and the exact message text and wait for a yes. Never send mail without a yes on the recipient and the text. The operator runs `info` to read the settings because its output includes the Bridge password. Never run `info` in a captured terminal, never ask for the Bridge password and never repeat it in a reply or a tracked file.

### Known Gaps

The source gives no shell send command and no send output line. The packet records local SMTP send as an approval rule, not as a command lookup. The Bridge password is separate from the Proton account password. The operator manages the mail client or script that talks to the local server.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Local SMTP Send section and its Access risk class. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Mail client configuration workflow and approval point before `info`. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Bridge password warning and client settings list. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/safety/bridge-password-request.md` | Manual playbook | Checks the Access approval and secret handling that also guards local SMTP send. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Diagnostics And Send
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `diagnostics-and-send/local-smtp-send.md`

Related references:
- [diagnostics-and-bad-events.md](diagnostics-and-bad-events.md) covers logs and bad event commands.
- [sign-in-and-account-status.md](../accounts-and-access/sign-in-and-account-status.md) covers `info` which prints the SMTP settings.
