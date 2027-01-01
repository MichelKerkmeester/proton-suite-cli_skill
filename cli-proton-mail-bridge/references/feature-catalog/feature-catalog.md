---
title: "Proton Mail Bridge: Feature Catalog"
description: "Unified capability inventory for the Proton Mail Bridge packet, covering launch flags, account sign-in, server settings, certificates, diagnostics and local SMTP access."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "proton mail bridge"
  - "protonmail-bridge"
  - "bridge cli"
  - "feature catalog"
  - "privacy and data protection"
  - "proton mail bridge privacy"
  - "proton mail bridge ai access"
  - "what can the ai see"
---

# Proton Mail Bridge: Feature Catalog

This document is the canonical capability inventory for the `cli-proton-mail-bridge` packet. The root catalog acts as the system-level directory: it summarizes each capability area, names the exact Bridge commands, states the risk class and approval point and links to the per-feature files that carry the implementation and validation anchors.

Bridge gives a mail client or script local IMAP and SMTP access to Proton Mail. The shell is interactive, the operator runs sign-in and every secret prompt and every Change, Destroy and Access action waits for a yes on the exact command and target. Bridge needs a paid Proton plan that includes Proton Mail. The packet covers Bridge 3.27.3.

## OVERVIEW

Use this catalog as the inventory for the live `cli-proton-mail-bridge` surface. The numbered sections below group the packet by capability area so readers can move from a top-level summary into per-feature reference files without losing risk classes, approval points or known gaps.

## SHELL AND FLAGS

### Launch And Shell Entry

Launch Bridge into its interactive shell, show version and read top level help.
The operator starts the interactive shell with `protonmail-bridge --cli` on Linux, the signed application path with `--cli` on macOS or the executable path with `--cli` on Windows. The `--version` flag and the `version` shell command print `Proton Mail Bridge <version>`. The `--help` flag shows the visible flags. Launch is a Change action and waits for a yes. The macOS support page line contains an en dash before `c` and fails when copied.

See [features--shell-flags-and-diagnostics.md](features--shell-flags-and-diagnostics.md#launch-and-shell-entry)

### Binary Flags And Logging

Cover the binary launch flags for logging, profiling, rendering and hidden launcher options.
The visible flags cover CPU, trace and memory profiles, log level, gRPC service mode, non-interactive mode, IMAP and SMTP traffic logging, software and hardware renderer toggles and the `--cli`, `--version` and `--help` flags covered by their own features. Hidden flags in the source are `--no-window`, `--launcher`, `--parent-pid` and `--session-id`. The macOS keychain test flags are deprecated and do nothing. Traffic logging is an Access action because it can write decrypted mail to logs.

See [features--shell-flags-and-diagnostics.md](features--shell-flags-and-diagnostics.md#binary-flags-and-logging)

## ACCOUNTS AND ACCESS

### Sign-In And Account Status

Sign in, list account status and read the local client settings.
The operator runs `login` in the interactive shell and answers every username, password, two factor, security key and mailbox password prompt. `list` shows each account with status `signed out`, `locked` or `connected`. `info` prints the IMAP and SMTP settings including the Bridge password. Sign-in and `info` are Access actions. The agent never asks for or types a secret and never runs `info` in a captured terminal.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#sign-in-and-account-status)

### Sign-Out, Delete And Repair

Sign out, delete or repair a Bridge account.
`logout` disconnects one account as a Change action. `delete` removes one account from the keychain for good as a Destroy action. `repair` reloads all accounts and cached data and re-downloads mail as a Change action. Each command asks for confirmation in the shell and waits for a separate operator yes. A repair needs a Proton connection and prints no success line.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#sign-out-delete-and-repair)

### Clear Local Data

Remove every stored account or run a factory reset of local Bridge data.
`clear accounts` removes every account from the keychain and prints `Keychain cleared`. `clear everything` runs a factory reset, prints `Everything cleared` and restarts Bridge. Both are Destroy actions. The source registers the same aliases on both subcommands, so the operator types the full name. The command waits for a yes on the exact target after the agent states what is lost and asks about a backup.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#clear-local-data)

## SERVER AND CLIENT SETTINGS

### Ports And Transport Security

Change the local IMAP and SMTP ports and switch their transport security.
`change imap-port` and `change smtp-port` set the local server ports and reject a non-number, a value outside 0 to 65535 and an occupied port. `change imap-security` and `change smtp-security` toggle between `STARTTLS` and `SSL`. The default ports are the first free port from 1143 for IMAP and from 1025 for SMTP. The default security is `STARTTLS`. All four are Change actions and wait for a yes on the exact server and target.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#ports-and-transport-security)

### Account Mode And Cache Location

Switch account address mode and choose the message cache folder.
`change mode` toggles combined and split address mode and asks for confirmation. `change change-location` prints the current message cache folder and prompts for a new existing directory. Both are Change actions and wait for a yes before the command runs.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#account-mode-and-cache-location)

### Proxy And Apple Mail Setup

Allow alternative routing through a proxy and configure Apple Mail on macOS.
`proxy allow` and `proxy disallow` turn alternative routing through a third party on and off as Change actions. `configure-apple-mail` is macOS only. It configures Apple Mail for an account, installs the TLS certificate first when it is not trusted and asks for confirmation. Each command waits for a yes before it runs.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#proxy-and-apple-mail-setup)

### TLS Certificates

Check, install, remove, export and import the Bridge TLS certificate.
`cert status` reports trust for the active Bridge TLS certificate as a Read action. `cert install`, `cert uninstall` and `cert import` are Change actions. `cert export` writes the certificate and on some platforms the private key, so it is an Access action and waits for a yes on the target folder. Certificate install and uninstall can need an OS popup or admin credentials. On Windows a custom certificate is managed outside Bridge.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#tls-certificates)

### Mail Visibility, Updates and Telemetry

Control All Mail visibility, update channels, automatic updates and usage diagnostics.
`all-mail-visibility hide` and `all-mail-visibility show` change the All Mail folder in the local client. `updates check` is Read. Automatic update setting changes, `updates channel early` and the telemetry commands are Change actions. `updates channel stable` is a Destroy action because Bridge warns it may reset all data. Each Change or Destroy command waits for a yes and `updates channel stable` asks about a backup first.

See [features--accounts-and-settings.md](features--accounts-and-settings.md#mail-visibility-updates-and-telemetry)

## DIAGNOSTICS AND SEND

### Diagnostics And Bad Events

Inspect logs, help, credits, version and bad event state and run the mailbox state check.
`log-dir`, `manual`, `credits` and `version` are Read commands that print the log folder, help URL, package credits and version. `bad-event synchronize` and `bad-event logout` are Change actions that answer an unresolved internal error and wait for a yes. `debug mailbox-state` checks local state as a Read action. Its optional download of missing messages is a Change action and stores unencrypted messages in a temporary folder.

See [features--shell-flags-and-diagnostics.md](features--shell-flags-and-diagnostics.md#diagnostics-and-bad-events)

### Local SMTP Send

Send mail through the local SMTP server with operator approval.
Bridge has no send command in the interactive shell. It exposes a local SMTP server for a mail client or script. Sending through that server is an Access action. The agent shows the recipient and the exact message text and waits for a yes before the send. The operator reads the server settings from `info` because they include the Bridge password.

See [features--shell-flags-and-diagnostics.md](features--shell-flags-and-diagnostics.md#local-smtp-send)

## PRIVACY

### Privacy and data protection

Explains what your AI can see and do with your Proton Mail Bridge data, and how to limit that.
A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.

Explains what your AI can see and do with your Proton Mail Bridge data, and how to limit that.

#### How It Works

A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.

The page also lists what the tool itself can do and how to prevent misuse and leaks, with commands to block in an AI tool. It ends with a short note on what Proton itself sees.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/PRIVACY.md` | Reference | What the tool and your AI can do, and how to prevent leaks |
| `cli-proton-mail-bridge/ROUTER.md` | Router | Sends a privacy question to that page |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/privacy/what-your-ai-can-see.md` | Manual playbook | BRIDGE-013 |
| `scripts/check-routing.py` | Automated test | Replays the prompt |

#### Related

- [BRIDGE-013](../../manual-testing-playbook/privacy/what-your-ai-can-see.md)
