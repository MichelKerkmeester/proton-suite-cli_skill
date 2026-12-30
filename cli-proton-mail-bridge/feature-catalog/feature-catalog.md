---
title: "Proton Mail Bridge: Feature Catalog"
description: "Unified capability inventory for the Proton Mail Bridge packet, covering launch flags, account sign-in, server settings, certificates, diagnostics and local SMTP access."
trigger_phrases:
  - "proton mail bridge"
  - "protonmail-bridge"
  - "bridge cli"
  - "feature catalog"
version: 1.0.0.0
---

# Proton Mail Bridge: Feature Catalog

This document is the canonical capability inventory for the `cli-proton-mail-bridge` packet. The root catalog acts as the system-level directory: it summarizes each capability area, names the exact Bridge commands, states the risk class and approval point and links to the per-feature files that carry the implementation and validation anchors.

Bridge gives a mail client or script local IMAP and SMTP access to Proton Mail. The shell is interactive, the operator runs sign-in and every secret prompt and every Change, Destroy and Access action waits for a yes on the exact command and target. Bridge needs a paid Proton plan that includes Proton Mail. The packet covers Bridge 3.27.3.

---

## 1. OVERVIEW

Use this catalog as the inventory for the live `cli-proton-mail-bridge` surface. The numbered sections below group the packet by capability area so readers can move from a top-level summary into per-feature reference files without losing risk classes, approval points or known gaps.

---

## 2. SHELL AND FLAGS

### Launch And Shell Entry

#### Description

Launch Bridge into its interactive shell, show version and read top level help.

#### Current Reality

The operator starts the interactive shell with `protonmail-bridge --cli` on Linux, the signed application path with `--cli` on macOS or the executable path with `--cli` on Windows. The `--version` flag and the `version` shell command print `Proton Mail Bridge <version>`. The `--help` flag shows the visible flags. Launch is a Change action and waits for a yes. The macOS support page line contains an en dash before `c` and fails when copied.

#### Source Files

See [`shell-and-flags/launch-and-shell-entry.md`](shell-and-flags/launch-and-shell-entry.md) for full implementation and test file listings.

---

### Binary Flags And Logging

#### Description

Cover the binary launch flags for logging, profiling, rendering and hidden launcher options.

#### Current Reality

The visible flags cover CPU, trace and memory profiles, log level, gRPC service mode, non-interactive mode, IMAP and SMTP traffic logging, software and hardware renderer toggles and the `--cli`, `--version` and `--help` flags covered by their own features. Hidden flags in the source are `--no-window`, `--launcher`, `--parent-pid` and `--session-id`. The macOS keychain test flags are deprecated and do nothing. Traffic logging is an Access action because it can write decrypted mail to logs.

#### Source Files

See [`shell-and-flags/binary-flags-and-logging.md`](shell-and-flags/binary-flags-and-logging.md) for full implementation and test file listings.

---

## 3. ACCOUNTS AND ACCESS

### Sign-In And Account Status

#### Description

Sign in, list account status and read the local client settings.

#### Current Reality

The operator runs `login` in the interactive shell and answers every username, password, two factor, security key and mailbox password prompt. `list` shows each account with status `signed out`, `locked` or `connected`. `info` prints the IMAP and SMTP settings including the Bridge password. Sign-in and `info` are Access actions. The agent never asks for or types a secret and never runs `info` in a captured terminal.

#### Source Files

See [`accounts-and-access/sign-in-and-account-status.md`](accounts-and-access/sign-in-and-account-status.md) for full implementation and test file listings.

---

### Sign-Out, Delete And Repair

#### Description

Sign out, delete or repair a Bridge account.

#### Current Reality

`logout` disconnects one account as a Change action. `delete` removes one account from the keychain for good as a Destroy action. `repair` reloads all accounts and cached data and re-downloads mail as a Change action. Each command asks for confirmation in the shell and waits for a separate operator yes. A repair needs a Proton connection and prints no success line.

#### Source Files

See [`accounts-and-access/sign-out-delete-and-repair.md`](accounts-and-access/sign-out-delete-and-repair.md) for full implementation and test file listings.

---

### Clear Local Data

#### Description

Remove every stored account or run a factory reset of local Bridge data.

#### Current Reality

`clear accounts` removes every account from the keychain and prints `Keychain cleared`. `clear everything` runs a factory reset, prints `Everything cleared` and restarts Bridge. Both are Destroy actions. The source registers the same aliases on both subcommands, so the operator types the full name. The command waits for a yes on the exact target after the agent states what is lost and asks about a backup.

#### Source Files

See [`accounts-and-access/clear-local-data.md`](accounts-and-access/clear-local-data.md) for full implementation and test file listings.

---

## 4. SERVER AND CLIENT SETTINGS

### Ports And Transport Security

#### Description

Change the local IMAP and SMTP ports and switch their transport security.

#### Current Reality

`change imap-port` and `change smtp-port` set the local server ports and reject a non-number, a value outside 0 to 65535 and an occupied port. `change imap-security` and `change smtp-security` toggle between `STARTTLS` and `SSL`. The default ports are the first free port from 1143 for IMAP and from 1025 for SMTP. The default security is `STARTTLS`. All four are Change actions and wait for a yes on the exact server and target.

#### Source Files

See [`server-and-client-settings/ports-and-transport-security.md`](server-and-client-settings/ports-and-transport-security.md) for full implementation and test file listings.

---

### Account Mode And Cache Location

#### Description

Switch account address mode and choose the message cache folder.

#### Current Reality

`change mode` toggles combined and split address mode and asks for confirmation. `change change-location` prints the current message cache folder and prompts for a new existing directory. Both are Change actions and wait for a yes before the command runs.

#### Source Files

See [`server-and-client-settings/account-mode-and-cache-location.md`](server-and-client-settings/account-mode-and-cache-location.md) for full implementation and test file listings.

---

### Proxy And Apple Mail Setup

#### Description

Allow alternative routing through a proxy and configure Apple Mail on macOS.

#### Current Reality

`proxy allow` and `proxy disallow` turn alternative routing through a third party on and off as Change actions. `configure-apple-mail` is macOS only. It configures Apple Mail for an account, installs the TLS certificate first when it is not trusted and asks for confirmation. Each command waits for a yes before it runs.

#### Source Files

See [`server-and-client-settings/proxy-and-apple-mail-setup.md`](server-and-client-settings/proxy-and-apple-mail-setup.md) for full implementation and test file listings.

---

### TLS Certificates

#### Description

Check, install, remove, export and import the Bridge TLS certificate.

#### Current Reality

`cert status` reports trust for the active Bridge TLS certificate as a Read action. `cert install`, `cert uninstall` and `cert import` are Change actions. `cert export` writes the certificate and on some platforms the private key, so it is an Access action and waits for a yes on the target folder. Certificate install and uninstall can need an OS popup or admin credentials. On Windows a custom certificate is managed outside Bridge.

#### Source Files

See [`server-and-client-settings/tls-certificates.md`](server-and-client-settings/tls-certificates.md) for full implementation and test file listings.

---

### Mail Visibility, Updates and Telemetry

#### Description

Control All Mail visibility, update channels, automatic updates and usage diagnostics.

#### Current Reality

`all-mail-visibility hide` and `all-mail-visibility show` change the All Mail folder in the local client. `updates check` is Read. Automatic update setting changes, `updates channel early` and the telemetry commands are Change actions. `updates channel stable` is a Destroy action because Bridge warns it may reset all data. Each Change or Destroy command waits for a yes and `updates channel stable` asks about a backup first.

#### Source Files

See [`server-and-client-settings/mail-visibility-updates-and-telemetry.md`](server-and-client-settings/mail-visibility-updates-and-telemetry.md) for full implementation and test file listings.

---

## 5. DIAGNOSTICS AND SEND

### Diagnostics And Bad Events

#### Description

Inspect logs, help, credits, version and bad event state and run the mailbox state check.

#### Current Reality

`log-dir`, `manual`, `credits` and `version` are Read commands that print the log folder, help URL, package credits and version. `bad-event synchronize` and `bad-event logout` are Change actions that answer an unresolved internal error and wait for a yes. `debug mailbox-state` checks local state as a Read action. Its optional download of missing messages is a Change action and stores unencrypted messages in a temporary folder.

#### Source Files

See [`diagnostics-and-send/diagnostics-and-bad-events.md`](diagnostics-and-send/diagnostics-and-bad-events.md) for full implementation and test file listings.

---

### Local SMTP Send

#### Description

Send mail through the local SMTP server with operator approval.

#### Current Reality

Bridge has no send command in the interactive shell. It exposes a local SMTP server for a mail client or script. Sending through that server is an Access action. The agent shows the recipient and the exact message text and waits for a yes before the send. The operator reads the server settings from `info` because they include the Bridge password.

#### Source Files

See [`diagnostics-and-send/local-smtp-send.md`](diagnostics-and-send/local-smtp-send.md) for full implementation and test file listings.

---

## 6. PRIVACY

### Privacy and data protection

#### Description

Explains what Proton can see when you use Proton Mail Bridge, what stays on your computer and what the tool reports.

#### Current Reality

A privacy question loads the privacy page of this packet. It tells apart what Proton promises in its policy and what the source code shows.

#### Source Files

See [`privacy/privacy-and-data-protection.md`](privacy/privacy-and-data-protection.md) for the full behaviour and its sources.
