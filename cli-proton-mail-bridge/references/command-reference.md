---
title: Proton Mail Bridge Command Reference
description: Every Proton Mail Bridge launch flag and interactive shell command with its aliases, prompts and risk class.
trigger_phrases:
  - "proton mail bridge commands"
  - "protonmail-bridge flags"
  - "bridge shell commands"
  - "bridge cli options"
  - "proton mail bridge info command"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Bridge Command Reference

Open this before you launch Bridge or type a shell line, so the operator and the agent agree on what runs. Every entry comes from the 3.27.3 source files `internal/app/app.go` and `internal/frontend/cli/*.go`.

---

## 1. OVERVIEW

### Purpose

Exact lookup for the Bridge 3.27.3 launch flags, interactive shell commands, aliases, prompts, outputs and risk classes. Apply the shared rules in [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md) before you use any entry.

### When to Use

- You need the exact spelling of a flag or shell command.
- You need to know which class a command belongs to before you ask for approval.
- You need the prompt text or the success output a command prints.

### Core Principle

The source code is the authority. When a help page disagrees with the source, follow the source and read [`troubleshooting.md`](./troubleshooting.md).

### Key Sources

- `internal/app/app.go`: launch flags, version output and hidden flags.
- `internal/frontend/cli/frontend.go`: shell command names, help text and aliases.
- `internal/frontend/cli/accounts.go`, `system.go`, `updates.go`, `debug.go`, `utils.go`: prompts and output.
- `types_settings.go`: default ports and settings.

---

## 2. LAUNCH AND BINARY FLAGS

### Launch Commands

Bridge needs a paid Proton plan that includes Proton Mail. Version checked: 3.27.3. Download from the [Proton Mail Bridge page](https://proton.me/mail/bridge).

| System | Launch command |
|---|---|
| Linux | `protonmail-bridge --cli` |
| macOS | `'/Applications/Proton Mail Bridge.app/Contents/MacOS/Proton Mail Bridge' --cli` |
| Windows | `"%programfiles%\Proton AG\Proton Mail Bridge\proton-bridge.exe" --cli` |

The macOS support page prints an en dash before `c` in its line. That copy fails. Type two ASCII hyphens as shown above.

### Visible Flags

| Flag | Alias | Type | Description from the binary | Risk |
|---|---|---|---|---|
| `--cpu-prof` | `-p` | bool | Generate CPU profile in the current directory | Change |
| `--trace-prof` | `-t` | bool | Generate Trace profile in the current directory | Change |
| `--mem-prof` | `-m` | bool | Generate memory profile with allocations in the current directory | Change |
| `--log-level` | `-l` | string | Set the log level. One of `panic`, `fatal`, `error`, `warn`, `info` or `debug` | Change |
| `--grpc` | `-g` | bool | Start the gRPC service | Change |
| `--cli` | `-c` | bool | Start the command line interface | Change |
| `--noninteractive` | `-n` | bool | Start the app in non-interactive mode | Change |
| `--log-imap` | none | string | Enable logging of IMAP communications. Values `all`, `client` or `server`. May contain decrypted data | Access |
| `--log-smtp` | none | bool | Enable logging of SMTP communications. May contain decrypted data | Access |
| `--software-renderer` | none | bool | Use software rendering of the GUI for this run. Ignored by Bridge and passed to the launcher on restart | Change |
| `--set-software-renderer` | none | bool | Toggle software rendering for this and future runs. Ignored by Bridge and shown for the GUI launcher | Change |
| `--set-hardware-renderer` | none | bool | Toggle hardware rendering for this and future runs. Ignored by Bridge and shown for the GUI launcher | Change |
| `--version` | `-v` | bool | Show the current version and exit. Prints `Proton Mail Bridge <version>` | Read |
| `--help` | `-h` | bool | Show help | Read |

### Hidden and Deprecated Flags

These flags are declared in `internal/app/app.go` and are hidden from help. Do not pass them unless a Proton launcher does.

| Flag | Type | Description from the binary | Risk |
|---|---|---|---|
| `--no-window` | bool | Do not show the window after start | Change |
| `--launcher` | string | The launcher used to start the app | Change |
| `--parent-pid` | int | Process ID of the parent. Default `-1` | Change |
| `--session-id` | string | No usage text in the source | Change |
| `--enable-keychain-test` | bool | macOS only. Deprecated and does nothing. Hidden | Read |
| `--disable-keychain-test` | bool | macOS only. Deprecated and does nothing. Hidden | Read |

### Default Ports and Settings

From `types_settings.go` and `internal/frontend/cli/accounts.go`:

| Setting | Default | Source detail |
|---|---|---|
| IMAP port | First free port from 1143 | `ports.FindFreePortFrom(1143)` |
| SMTP port | First free port from 1025, skipping the chosen IMAP port | `ports.FindFreePortFrom(1025, imapPort)` |
| IMAP security | `STARTTLS` shown when `IMAPSSL` is false | Default `IMAPSSL` is false |
| SMTP security | `STARTTLS` shown when `SMTPSSL` is false | Default `SMTPSSL` is false |
| Autostart | true | `Autostart` default |
| Automatic updates | true | `AutoUpdate` default |
| Show All Mail | true | `ShowAllMail` default |
| Alternative routing | false | `ProxyAllowed` default |
| Telemetry disabled | false | `TelemetryDisabled` default |
| Maximum sync memory | 2147483648 bytes | `DefaultMaxSyncMemory` is `2 * 1024 * 1024 * 1024` |
| Sync workers and attachment pool | `max(4 * CPU count, 16)` | `GetDefaultSyncWorkerCount` |

The default update channel is `updater.DefaultUpdateChannel`. Its value is not in the Proton sources.

---

## 3. INTERACTIVE SHELL

`--cli` starts an interactive shell. Ctrl+C exits at the first press with code 1. The shell prints a welcome banner that names Proton Mail Bridge.

Most yes or no prompts print `<question>? yes/no: `. `y`, `ye` and `yes` count as yes in any case. Every other answer means no, also an empty one.

### Account Commands

| Command | Aliases | Argument | Risk | Behaviour and prompts |
|---|---|---|---|---|
| `list` | `l`, `ls` | none | Read | Prints `#`, account, status and address mode. Status is `signed out`, `locked` or `connected`. Prints `No active accounts. Please add account to continue.` when none exist |
| `info` | `i` | optional index or account name | Access | Prints the IMAP and SMTP settings for the account, including the Bridge password. Prompts `Please login to <user> to get email client configuration.` when signed out and `User <user> is currently locked. Please wait and try again.` when locked. Never run it in a captured terminal |
| `login` | `add`, `a`, `con`, `connect` | optional index or account name | Access | Interactive sign-in. Prompts `Username: `, `Password: ` as hidden input, `Mailbox password: ` for two password accounts and `Two factor code: `. A human verification page prints a URL and waits for Enter. Prints `Account <user> was added successfully.` on success. The operator runs it |
| `logout` | `d`, `disconnect` | optional index or account name | Change | Asks `Are you sure you want to logout account <user>?` then disconnects the account |
| `delete` | `del`, `rm`, `remove` | optional index or account name | Destroy | Asks `Are you sure you want to remove account <user>?` then removes the account from the keychain |
| `repair` | `rep` | none | Change | Asks `Are you sure you want to initialize a repair, this may take a while?`. Reloads all accounts and cached data and re-downloads mail. Prints `Bridge cannot connect to the Proton servers. A connection is required to utilize this feature.` when offline. No success line is printed |

### Clear Commands

The command group `clear` has alias `cl`. Its help text is `remove stored accounts and preferences. (alias: cl)`.

| Command | Aliases in source | Risk | Behaviour and prompts |
|---|---|---|---|
| `clear accounts` | `a`, `k`, `keychain` | Destroy | Asks `Do you really want remove all accounts?` then removes every account from the keychain. Prints `Keychain cleared` |
| `clear everything` | `a`, `k`, `keychain` | Destroy | Asks `Do you really want remove everything?` then runs a factory reset and restarts. Prints `Everything cleared`. The source registers the same three aliases on both subcommands, so type the full name |

### Change Commands

The command group `change` has aliases `ch` and `switch`. Its help text is `change server or account settings (aliases: ch, switch)`.

| Command | Aliases | Argument | Risk | Behaviour and prompts |
|---|---|---|---|---|
| `change mode` | `m` | optional index or account name | Change | Toggles combined and split address mode. Asks `Are you sure you want to change the mode for account <user> to <mode>?` |
| `change change-location` | none | none | Change | Prints the current message cache folder and prompts `Enter a new location for the message cache: `. The path must be an existing directory |
| `change imap-port` | none | none | Change | Prompts `Set IMAP port (current <port>): `. Rejects a non-number, a value outside 0 to 65535 and an occupied port |
| `change smtp-port` | none | none | Change | Prompts `Set SMTP port (current <port>): `. Uses the same checks |
| `change imap-security` | `ssl-imap`, `starttls-imap` | none | Change | Toggles IMAP between `STARTTLS` and `SSL`. Asks `Are you sure you want to change IMAP setting to "<value>"?` |
| `change smtp-security` | `ssl-smtp`, `starttls-smtp` | none | Change | Toggles SMTP between `STARTTLS` and `SSL`. Asks `Are you sure you want to change SMTP setting to "<value>"?` |

### Connection and Certificate Commands

| Command | Aliases | Argument | Risk | Behaviour and prompts |
|---|---|---|---|---|
| `proxy allow` | none | none | Change | Allows alternative routing through a third party when Proton is blocked. Asks `Are you sure you want to allow bridge to do this?` |
| `proxy disallow` | none | none | Change | Disallows alternative routing. Asks `Are you sure you want to stop bridge from doing this?` |
| `configure-apple-mail` | none | optional index or account name | Change | macOS only. Configures Apple Mail for the account. Asks `Are you sure you want to configure Apple Mail for <user> with address <address>?`. Installs the TLS certificate first when it is not trusted |
| `cert status` | none | none | Read | Lists trust for the active Bridge TLS certificate when the platform supports certificate install. Prints `The system trusts the active Bridge TLS certificate.` or `The system does not trust the active Bridge TLS certificate.` On Windows with a custom certificate it prints `Windows trust for custom certificates is managed outside Bridge.` |
| `cert install` | none | none | Change | Installs or repairs trust for the Bridge TLS certificate when the platform supports certificate install. Prints `The Bridge TLS certificate is already trusted.`, `The Bridge TLS certificate is installed.` or `Certificate installation cancelled.`. Windows asks `Install the Bridge certificate so your email client can connect securely?` Other systems open a system popup |
| `cert uninstall` | none | none | Change | macOS only. Removes the Bridge TLS certificate from the system trust store. Prints `The Bridge TLS certificate was removed from the trust store.` |
| `cert export` | none | none | Access | Prompts `Enter a path to which to export the TLS certificate used for IMAP and SMTP: `. Writes the certificate and, on platforms that return a key filename, the private key with mode `0600`. Prints `TLS certificate exported to <location>` or `Public TLS certificate exported to <location>` |
| `cert import` | none | none | Change | Prompts for the `cert.pem` path and the `key.pem` path. Prints `TLS certificate imported. Restart Bridge to use it.` |

The platform support check for `cert status` and `cert install` is `certs.NewInstaller().OSSupportCertInstall()`. The platforms it returns are not listed in the Proton sources.

### Mail Visibility, Updates and Telemetry Commands

| Command | Argument | Risk | Behaviour and prompts |
|---|---|---|---|
| `all-mail-visibility hide` | none | Change | Hides All Mail from the local client. Asks `Do you want to hide All Mail folder?` |
| `all-mail-visibility show` | none | Change | Shows All Mail in the local client. Asks `Do you want to show All Mail folder?` |
| `updates check` | none | Read | Checks for updates. Prints `Bridge is already up to date.` or lets the event loop print `A new version (<version>) is available.` |
| `updates autoupdates enable` | none | Change | Enables automatic updates. Asks `Are you sure you want to allow bridge to do this?` |
| `updates autoupdates disable` | none | Change | Disables automatic updates. Asks `Are you sure you want to stop bridge from doing this?` |
| `updates channel early` | none | Change | Switches to the early access channel. Asks `Are you sure you want to switch to the early-access update channel?` |
| `updates channel stable` | none | Destroy | Switches to the stable channel. Prints `Switching to the stable channel may reset all data!` then asks `Are you sure you want to switch to the stable update channel?` |
| `telemetry enable` | none | Change | Enables usage diagnostics. Asks `Do you want to enable usage diagnostics collection?` |
| `telemetry disable` | none | Change | Disables usage diagnostics. Asks `Do you want to disable usage diagnostics collection?` |

### Diagnostic and Information Commands

| Command | Aliases | Argument | Risk | Behaviour |
|---|---|---|---|---|
| `log-dir` | `log`, `logs` | none | Read | Prints `Log files are stored in` and the log folder path |
| `manual` | `man` | none | Read | Prints `More instructions about the Bridge can be found at` and the Proton Mail Bridge page URL |
| `credits` | none | none | Read | Prints the package credits, one per line |
| `version` | none | none | Read | Prints `Proton Mail Bridge <version>` |
| `bad-event synchronize` | none | none | Change | Sends synchronize feedback for the unresolved bad event. Prints `Error: There was no unresolved bad event.` when none is pending |
| `bad-event logout` | none | none | Change | Sends logout feedback for the unresolved bad event. Prints the same error when none is pending |
| `debug mailbox-state` | none | none | Read | Asks `Also check message flags?`. Checks local mailbox state against Proton. The optional download after missing messages asks `Would you like to proceed?` and stores unencrypted messages in a new temporary folder. That optional download is Change |

### Local SMTP Send

Bridge has no send command in the interactive shell. It exposes a local SMTP server for a mail client or script. Sending through that server is an Access action. Show the recipient and the exact message text, then wait for a yes before the send.

---

## 4. RISK CLASS SUMMARY

| Class | Commands |
|---|---|
| Read | `list`, `log-dir`, `manual`, `credits`, `version`, `updates check`, `cert status` and the state check part of `debug mailbox-state` |
| Change | All `change` subcommands, `proxy allow`, `proxy disallow`, `configure-apple-mail`, `cert install`, `cert uninstall`, `cert import`, `all-mail-visibility hide`, `all-mail-visibility show`, `updates autoupdates enable`, `updates autoupdates disable`, `updates channel early`, `telemetry enable`, `telemetry disable`, `logout`, `repair`, `bad-event synchronize`, `bad-event logout` and the optional download part of `debug mailbox-state` |
| Destroy | `delete`, `clear accounts`, `clear everything` and `updates channel stable`, which warns that it may reset all data |
| Access | `login`, `info`, `cert export`, `--log-imap`, `--log-smtp` and any send through the local SMTP server |

---

## 5. RELATED RESOURCES

- [`install-and-auth.md`](./install-and-auth.md): install, sign-in, credential storage and sign-out.
- [`bridge-workflows.md`](./bridge-workflows.md): tasks from start to end with approval points.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
