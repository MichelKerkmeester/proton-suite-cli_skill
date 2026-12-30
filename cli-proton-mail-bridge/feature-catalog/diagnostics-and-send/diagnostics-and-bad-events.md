---
title: "Diagnostics And Bad Events"
description: "Inspect logs, help, credits, version and bad event state and run the mailbox state check."
trigger_phrases:
  - "Diagnostics And Bad Events"
  - "bridge log-dir command"
  - "bridge bad-event synchronize"
  - "bridge debug mailbox-state"
  - "bridge credits command"
version: 1.0.1.0
---

# Diagnostics And Bad Events (log-dir, manual, credits, version, bad-event, debug mailbox-state)

## 1. OVERVIEW

Inspect logs, help, credits, version and bad event state and run the mailbox state check.

The operator uses these commands to find logs, read help and package credits, check version, answer an unresolved internal error and compare local mailbox state with Proton. The read commands run when asked. The bad event commands and the optional mailbox download are Change actions that wait for a yes.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Aliases | Risk | Effect |
|---|---|---|---|
| `log-dir` | `log`, `logs` | Read | Prints `Log files are stored in` and the log folder path |
| `manual` | `man` | Read | Prints `More instructions about the Bridge can be found at` and the Proton Mail Bridge page URL |
| `credits` | none | Read | Prints the package credits, one per line |
| `version` | none | Read | Prints `Proton Mail Bridge <version>` |
| `bad-event synchronize` | none | Change | Sends synchronize feedback for the unresolved bad event. Prints `Error: There was no unresolved bad event.` when none is pending |
| `bad-event logout` | none | Change | Sends logout feedback for the unresolved bad event. Prints the same error when none is pending |
| `debug mailbox-state` | none | Read | Asks `Also check message flags?`. Checks local mailbox state against Proton. The optional download after missing messages asks `Would you like to proceed?` and stores unencrypted messages in a new temporary folder. That optional download is Change |

### Approval And Gaps

The read commands run when the request asks for them. Show `bad-event synchronize` or `bad-event logout` and wait for a yes on one command. The operator chooses which path when Bridge prints `Internal Error` and lists both commands. `debug mailbox-state` prints `Starting state check. Note that depending on your message count this may take a while.` and ends with `State check finished, see log for more details.`. When the check finds missing messages it offers a download. Say that the messages are stored unencrypted on disk and wait for a yes before answering yes to `Would you like to proceed?`. `State check failed : <error>` means the check could not finish.

The bad event commands print `Error: There was no unresolved bad event.` when nothing is pending. `bad-event logout` leaves the account logged out on purpose, so sign in again with `login` when ready. Logs can hold readable mail if traffic logging was on. Treat logs as private data and stop traffic logging after the task. If the logs path cannot be resolved Bridge prints `Failed to determine location of log files`.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Diagnostic commands, aliases, prompts and risk classes. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Bad event, mailbox state and log path symptoms and fixes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Log folder, private log warning and temp folder table. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/bad-event-recovery.md` | Manual playbook | Checks that an internal error request asks the operator to choose and waits for a yes on `bad-event synchronize` or `bad-event logout`. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Diagnostics And Send
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `diagnostics-and-send/diagnostics-and-bad-events.md`

Related references:
- [local-smtp-send.md](local-smtp-send.md) covers sending through the local SMTP server.
- [binary-flags-and-logging.md](../shell-and-flags/binary-flags-and-logging.md) covers traffic logging flags that can write decrypted mail to logs.
- [sign-out-delete-and-repair.md](../accounts-and-access/sign-out-delete-and-repair.md) covers repair and account recovery.
