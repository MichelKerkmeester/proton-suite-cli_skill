---
title: Proton Mail Bridge Workflows
description: Seven end to end Proton Mail Bridge tasks with the exact commands, the approval point and the result to check.
trigger_phrases:
  - "proton mail bridge workflow"
  - "set up a mail client with bridge"
  - "change the bridge imap port"
  - "bridge certificate install"
  - "repair proton bridge accounts"
  - "reset proton mail bridge"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Bridge Workflows

Walk one task from the first command to the final check. Each task names the approval point and the output that proves the result.

---

## 1. OVERVIEW

### Purpose

Turn a Bridge request into a short, approved sequence that ends with a result the operator can see. Every prompt and output line comes from Bridge 3.27.3 source.

### When to Use

- The operator asks for a full task instead of a single command.
- You need to know where approval happens in a sequence.
- You need the check that proves the task worked.

### Prerequisites

- Read [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md) and [`command-reference.md`](./command-reference.md) first.
- Bridge needs a paid Proton plan that includes Proton Mail.
- The operator runs every sign-in and every prompt that asks for a secret.

---

## 2. WORKFLOW 1: SIGN IN AND CONNECT AN ACCOUNT

Goal: add a Proton account to Bridge and confirm it is connected.

1. Start the shell with the system launch command, for example `protonmail-bridge --cli` on Linux. Starting the shell is a Change action, so show the command and wait for a yes.
2. The operator types `login` and answers the prompts. `login` is an Access action. The agent never types the username password, two factor code, security key PIN or mailbox password.
3. If Bridge prints a human verification URL, the operator opens it in a browser and presses Enter in the shell.
4. Run `list`. It is a Read action.

**Approval point**: before the launch command and again before the operator starts `login`. The yes covers that command and that account only.

**Check the result**: `login` prints `Account <user> was added successfully.` and `list` shows the account with status `connected`. If the status is `signed out`, sign in again. If it is `locked`, wait and run `list` again.

---

## 3. WORKFLOW 2: CONFIGURE A MAIL CLIENT

Goal: give a mail client the local IMAP and SMTP settings for a connected account.

1. Confirm the account is connected with `list`.
2. The operator runs `info` and then `info <index or account name>` when more than one account exists. `info` is an Access action because it prints the Bridge password. Show the command and wait for a yes. Do not run `info` in a captured terminal.
3. The operator reads the IMAP and SMTP sections: Address, port, Username, Bridge password and Security. The default security is `STARTTLS` because the SSL settings start as false.
4. Enter those values in the mail client. The client talks to the local Bridge server, so Bridge must stay running.
5. If the client rejects the certificate, run Workflow 4 first.

**Approval point**: before `info`. The Bridge password stays in the operator view and never enters the conversation or a file.

**Check the result**: the mail client connects and syncs folders. `list` still shows `connected`. If the client cannot connect, check the port in the client against the current port in `info`.

---

## 4. WORKFLOW 3: CHANGE THE IMAP OR SMTP PORT

Goal: move the local server to a port the operator chooses.

1. Ask which port the operator wants and why. Check that the port is between 0 and 65535 and is free.
2. Run `change imap-port` or `change smtp-port`. It is a Change action. Show the command and the target port, then wait for a yes.
3. Bridge prompts `Set IMAP port (current <port>): ` or `Set SMTP port (current <port>): `. Type the port.
4. If the port is busy Bridge prints `Port <number> is occupied by another process.` If the value is out of range it prints `Input <value> is not a valid port number.` Pick another free port and ask for a new yes.
5. The operator runs `info` to read the new setting. This is a separate Access action.

**Approval point**: before `change imap-port` or `change smtp-port` and a new yes for a different port. A yes for one server does not cover the other.

**Check the result**: the operator sees the new port in the IMAP or SMTP section of `info`. Update the mail client to the same port. Bridge picks the first free port from 1143 for IMAP and from 1025 for SMTP only at first start, so the chosen value replaces that default.

---

## 5. WORKFLOW 4: TRUST THE TLS CERTIFICATE

Goal: make the system and the mail client trust the Bridge TLS certificate.

1. Run `cert status`. It is a Read action. It prints `The system does not trust the active Bridge TLS certificate.` when trust is missing.
2. If trust is missing, run `cert install`. It is a Change action. On Windows with a custom certificate Bridge prints `Windows trust for custom certificates is managed outside Bridge.` and you must stop.
3. On Windows Bridge asks `Install the Bridge certificate so your email client can connect securely?`. On other systems a system popup appears and Bridge prints `Please provide your credentials in the system popup dialog in order to continue.` The operator enters the OS credentials.
4. If a client needs the certificate file, the operator runs `cert export`. It is an Access action because it can write the private key. Ask for a yes on the target folder.
5. Run `cert status` again. It is a Read action.

**Approval point**: before `cert install`, before `cert export` and before any OS credential popup. The yes names the system trust store or the export folder.

**Check the result**: `cert status` prints `The system trusts the active Bridge TLS certificate.` For `cert install`, Bridge prints `The Bridge TLS certificate is installed.` or `The Bridge TLS certificate is already trusted.`. If the operator cancelled the popup, Bridge prints `Certificate installation cancelled.`

---

## 6. WORKFLOW 5: REPAIR AN ACCOUNT OR CLEAR A BAD EVENT

Goal: fix a sync problem or an internal bad event.

1. Run `list` to see the account state.
2. If Bridge printed `Internal Error` and listed `bad-event synchronize` or `bad-event logout`, ask the operator which path to take. Both are Change actions. Run the chosen command.
3. If there is no bad event but the account needs a full reload, run `repair`. It is a Change action. Bridge asks `Are you sure you want to initialize a repair, this may take a while?`.
4. `repair` needs a Proton connection. When Bridge is offline it prints `Bridge cannot connect to the Proton servers. A connection is required to utilize this feature.`.
5. Run `log-dir` to find the log folder. It is a Read action.

**Approval point**: before `repair`, `bad-event synchronize` or `bad-event logout`. A yes covers one command only. A repair can take a long time, so say that before you ask.

**Check the result**: `list` shows `connected` when the account works again. The event loop prints `A sync has begun for <user>.` and `A sync has finished for <user>.` `repair` prints no success line in the source. Check the log folder with `log-dir` when the state stays wrong. `bad-event` prints `Error: There was no unresolved bad event.` when nothing is pending.

---

## 7. WORKFLOW 6: RESET LOCAL BRIDGE DATA

Goal: remove local Bridge state for a clean start.

1. Confirm what the operator wants removed. `clear accounts` removes every account from the keychain. `clear everything` runs a factory reset and restarts Bridge.
2. Ask whether a backup of needed mail exists. The cached mail and settings go away. Say plainly what is lost.
3. Run `clear accounts` or `clear everything`. Both are Destroy actions. Show the exact command and wait for a yes on that target.
4. Bridge asks `Do you really want remove all accounts?` or `Do you really want remove everything?`. The operator confirms in the shell.
5. For `clear everything`, Bridge prints `Everything cleared` and restarts. For `clear accounts`, Bridge prints `Keychain cleared`.
6. Sign in again with Workflow 1 or configure the mail client again.

**Approval point**: before the Destroy command. A yes for `clear accounts` is not a yes for `clear everything`.

**Check the result**: the success line matches the command. After a restart `list` shows no account until the operator signs in again. The `clear everything` path does not remove the OS app itself.

---

## 8. WORKFLOW 7: HIDE ALL MAIL AND TURN OFF TELEMETRY

Goal: reduce what the local client lists and stop usage diagnostics.

1. Run `all-mail-visibility hide`. It is a Change action. Bridge asks `Do you want to hide All Mail folder?`.
2. Run `telemetry disable`. It is a Change action. Bridge asks `Do you want to disable usage diagnostics collection?`.
3. Show both commands and targets before the first yes.

**Approval point**: one yes per command. A yes for `all-mail-visibility hide` does not cover `telemetry disable`.

**Check the result**: run each command again as a check. When All Mail is hidden Bridge prints `All Mail folder is not listed in your local client.`. When telemetry is off Bridge prints `Usage diagnostics collection is disabled.`. These repeat runs print the current state and ask no question.

---

## 9. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): exact flag, command, prompt and risk class.
- [`install-and-auth.md`](./install-and-auth.md): install, sign-in and stored files.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared approval and secret rules.
