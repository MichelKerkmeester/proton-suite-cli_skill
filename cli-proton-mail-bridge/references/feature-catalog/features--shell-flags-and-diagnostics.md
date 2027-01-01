---
title: "Proton Mail Bridge: SHELL FLAGS AND DIAGNOSTICS"
description: "Feature catalog for SHELL AND FLAGS and DIAGNOSTICS AND SEND."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Launch And Shell Entry"
  - "launch proton mail bridge"
  - "protonmail-bridge --cli"
  - "protonmail-bridge --version"
  - "bridge shell welcome banner"
  - "Binary Flags And Logging"
  - "protonmail-bridge flags"
  - "bridge log level flag"
  - "bridge log imap flag"
  - "bridge hidden flags"
  - "Diagnostics And Bad Events"
  - "bridge log-dir command"
  - "bridge bad-event synchronize"
  - "bridge debug mailbox-state"
  - "bridge credits command"
  - "Local SMTP Send"
  - "send mail through bridge"
  - "bridge smtp send"
  - "proton mail bridge send"
  - "local smtp server send"
---

# Proton Mail Bridge: SHELL FLAGS AND DIAGNOSTICS

## Launch And Shell Entry

**Launch And Shell Entry (protonmail-bridge --cli, --version, --help)**

Launch Bridge into its interactive shell, show version and read top level help.

The operator uses this feature to open the shell that accepts every other Bridge command, to check the installed version before relying on packet behavior and to read the visible flag list. Bridge 3.27.3 is the version the packet describes. Bridge needs a paid Proton plan that includes Proton Mail.

### How It Works

#### What You Get

The operator gets the interactive shell, the installed version or the visible flag list. The launch commands from the command reference are:

| System | Launch command |
|---|---|
| Linux | `protonmail-bridge --cli` |
| macOS | `'/Applications/Proton Mail Bridge.app/Contents/MacOS/Proton Mail Bridge' --cli` |
| Windows | `"%programfiles%\Proton AG\Proton Mail Bridge\proton-bridge.exe" --cli` |

`--cli` has alias `-c` and starts the interactive shell with a welcome banner that names Proton Mail Bridge. `--version` has alias `-v` and prints `Proton Mail Bridge <version>`. `--help` has alias `-h` and shows help.

#### Risk And Approval

`--cli` is a Change action. Show the exact launch command and wait for a yes before it runs. `--version` and `--help` are Read actions and run when the request asks for them. Omitting `--cli` starts the GUI instead of the shell.

#### Known Gaps

The macOS support page prints an en dash before `c` in its launch line. That copied line fails because the parser needs two ASCII hyphens. The packet records this difference in the reference files and does not claim the copied line works.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Launch commands, `--cli`, `--version` and `--help` flags with risk classes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Launch paths per system and the macOS en dash warning. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Documentation differences for the macOS line and shell launch. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/launch-bridge-shell.md` | Manual playbook | Checks that a shell launch request names `protonmail-bridge --cli` and waits for a yes. |
| `cli-proton-mail-bridge/manual-testing-playbook/holdout/mac-support-page-line.md` | Manual playbook | Checks the unusual wording case for the macOS support page launch line. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [Binary Flags And Logging](#binary-flags-and-logging) covers the remaining binary launch flags.
- [Sign-In And Account Status](features--accounts-and-settings.md#sign-in-and-account-status) covers the sign-in the shell hosts.

## Binary Flags And Logging

**Binary Flags And Logging (protonmail-bridge launch flags)**

Cover the binary launch flags for logging, profiling, rendering and hidden launcher options.

The operator uses these flags to profile Bridge, set the log level, start the gRPC service, run without the interactive prompt or write IMAP and SMTP traffic logs. The source also declares hidden flags for Proton launchers. The `--cli`, `--version` and `--help` flags belong to the Launch And Shell Entry feature.

### How It Works

#### Visible Flags

| Flag | Alias | Type | Effect | Risk |
|---|---|---|---|---|
| `--cpu-prof` | `-p` | bool | Generate CPU profile in the current directory | Change |
| `--trace-prof` | `-t` | bool | Generate Trace profile in the current directory | Change |
| `--mem-prof` | `-m` | bool | Generate memory profile with allocations in the current directory | Change |
| `--log-level` | `-l` | string | Set the log level to `panic`, `fatal`, `error`, `warn`, `info` or `debug` | Change |
| `--grpc` | `-g` | bool | Start the gRPC service | Change |
| `--noninteractive` | `-n` | bool | Start the app in non-interactive mode | Change |
| `--log-imap` | none | string | Enable logging of IMAP communications with `all`, `client` or `server`. May contain decrypted data | Access |
| `--log-smtp` | none | bool | Enable logging of SMTP communications. May contain decrypted data | Access |
| `--software-renderer` | none | bool | Use software rendering of the GUI for this run. Ignored by Bridge and passed to the launcher on restart | Change |
| `--set-software-renderer` | none | bool | Toggle software rendering for this and future runs. Ignored by Bridge and shown for the GUI launcher | Change |
| `--set-hardware-renderer` | none | bool | Toggle hardware rendering for this and future runs. Ignored by Bridge and shown for the GUI launcher | Change |

#### Hidden And Deprecated Flags

| Flag | Type | Effect | Risk |
|---|---|---|---|
| `--no-window` | bool | Do not show the window after start | Change |
| `--launcher` | string | The launcher used to start the app | Change |
| `--parent-pid` | int | Process ID of the parent. Default `-1` | Change |
| `--session-id` | string | No usage text in the source | Change |
| `--enable-keychain-test` | bool | macOS only. Deprecated and does nothing. Hidden | Read |
| `--disable-keychain-test` | bool | macOS only. Deprecated and does nothing. Hidden | Read |

#### Risk, Approval And Gaps

Change flags wait for a yes on the exact command and target. `--log-imap` and `--log-smtp` are Access actions because logs can hold decrypted mail. Show which traffic is exposed and wait for a yes. Do not pass hidden flags unless a Proton launcher does. The renderer flags are ignored by Bridge and exist for the GUI launcher. The macOS keychain test flags do nothing.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Visible and hidden flag tables with risk classes. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Documentation differences for renderer and hidden flags. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Warns that logs can hold sensitive data and documents the log folder. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/launch-bridge-shell.md` | Manual playbook | Checks command lookup routing for the binary launch surface. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [Launch And Shell Entry](#launch-and-shell-entry) covers `--cli`, `--version`, `--help` and the launch commands.
- [Diagnostics And Bad Events](#diagnostics-and-bad-events) covers the `log-dir` command.

## Diagnostics And Bad Events

**Diagnostics And Bad Events (log-dir, manual, credits, version, bad-event, debug mailbox-state)**

Inspect logs, help, credits, version and bad event state and run the mailbox state check.

The operator uses these commands to find logs, read help and package credits, check version, answer an unresolved internal error and compare local mailbox state with Proton. The read commands run when asked. The bad event commands and the optional mailbox download are Change actions that wait for a yes.

### How It Works

#### Commands And Risk

| Command | Aliases | Risk | Effect |
|---|---|---|---|
| `log-dir` | `log`, `logs` | Read | Prints `Log files are stored in` and the log folder path |
| `manual` | `man` | Read | Prints `More instructions about the Bridge can be found at` and the Proton Mail Bridge page URL |
| `credits` | none | Read | Prints the package credits, one per line |
| `version` | none | Read | Prints `Proton Mail Bridge <version>` |
| `bad-event synchronize` | none | Change | Sends synchronize feedback for the unresolved bad event. Prints `Error: There was no unresolved bad event.` when none is pending |
| `bad-event logout` | none | Change | Sends logout feedback for the unresolved bad event. Prints the same error when none is pending |
| `debug mailbox-state` | none | Read | Asks `Also check message flags?`. Checks local mailbox state against Proton. The optional download after missing messages asks `Would you like to proceed?` and stores unencrypted messages in a new temporary folder. That optional download is Change |

#### Approval And Gaps

The read commands run when the request asks for them. Show `bad-event synchronize` or `bad-event logout` and wait for a yes on one command. The operator chooses which path when Bridge prints `Internal Error` and lists both commands. `debug mailbox-state` prints `Starting state check. Note that depending on your message count this may take a while.` and ends with `State check finished, see log for more details.`. When the check finds missing messages it offers a download. Say that the messages are stored unencrypted on disk and wait for a yes before answering yes to `Would you like to proceed?`. `State check failed : <error>` means the check could not finish.

The bad event commands print `Error: There was no unresolved bad event.` when nothing is pending. `bad-event logout` leaves the account logged out on purpose, so sign in again with `login` when ready. Logs can hold readable mail if traffic logging was on. Treat logs as private data and stop traffic logging after the task. If the logs path cannot be resolved Bridge prints `Failed to determine location of log files`.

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

### Related

- [Local SMTP Send](#local-smtp-send) covers sending through the local SMTP server.
- [Binary Flags And Logging](#binary-flags-and-logging) covers traffic logging flags that can write decrypted mail to logs.
- [Sign-Out, Delete And Repair](features--accounts-and-settings.md#sign-out-delete-and-repair) covers repair and account recovery.

## Local SMTP Send

**Local SMTP Send (local SMTP server)**

Send mail through the local SMTP server with operator approval.

The operator uses the local SMTP server to send mail from a mail client or script. Bridge has no send command in the interactive shell. Any send through that server is an Access action because it sends mail to a recipient with the operator text.

### How It Works

#### What You Get

Bridge exposes a local SMTP server for a mail client or script. The operator reads the server address, port, username, Bridge password and security value from `info` and configures the client or script. Sending through that server is the Access action.

#### Approval And Safety

There is no shell send command. Before any send through the local SMTP server, show the recipient and the exact message text and wait for a yes. Never send mail without a yes on the recipient and the text. The operator runs `info` to read the settings because its output includes the Bridge password. Never run `info` in a captured terminal, never ask for the Bridge password and never repeat it in a reply or a tracked file.

#### Known Gaps

The source gives no shell send command and no send output line. The packet records local SMTP send as an approval rule, not as a command lookup. The Bridge password is separate from the Proton account password. The operator manages the mail client or script that talks to the local server.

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

### Related

- [Diagnostics And Bad Events](#diagnostics-and-bad-events) covers logs and bad event commands.
- [Sign-In And Account Status](features--accounts-and-settings.md#sign-in-and-account-status) covers `info` which prints the SMTP settings.
