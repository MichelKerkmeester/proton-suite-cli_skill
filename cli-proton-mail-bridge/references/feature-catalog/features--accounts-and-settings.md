---
title: "Proton Mail Bridge: ACCOUNTS AND SETTINGS"
description: "Feature catalog for ACCOUNTS AND ACCESS and SERVER AND CLIENT SETTINGS."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Sign-In And Account Status"
  - "proton mail bridge sign in"
  - "bridge login command"
  - "bridge list accounts"
  - "bridge info command"
  - "Sign-Out, Delete And Repair"
  - "bridge logout command"
  - "bridge delete account"
  - "bridge repair accounts"
  - "protonmail-bridge repair"
  - "Clear Local Data"
  - "bridge clear accounts"
  - "bridge clear everything"
  - "reset proton mail bridge"
  - "bridge factory reset"
  - "Ports And Transport Security"
  - "change the bridge imap port"
  - "change the bridge smtp port"
  - "bridge imap security starttls"
  - "bridge smtp ssl"
  - "Account Mode And Cache Location"
  - "bridge change mode"
  - "bridge change change-location"
  - "bridge message cache folder"
  - "bridge combined address mode"
  - "Proxy And Apple Mail Setup"
  - "bridge proxy allow"
  - "bridge alternative routing"
  - "configure apple mail bridge"
  - "bridge configure-apple-mail"
  - "TLS Certificates"
  - "bridge cert status"
  - "bridge cert install"
  - "bridge cert export"
  - "bridge certificate install"
  - "Mail Visibility, Updates and Telemetry"
  - "bridge all-mail-visibility hide"
  - "bridge updates check"
  - "bridge telemetry disable"
  - "bridge update channel"
---

# Proton Mail Bridge: ACCOUNTS AND SETTINGS

## Sign-In And Account Status

**Sign-In And Account Status (login, list, info)**

Sign in, list account status and read the local client settings.

The operator uses these commands to add a Proton account to Bridge, check whether each account is connected and read the IMAP and SMTP settings a mail client needs. The operator owns sign-in and every secret prompt. The agent never asks for or types a Proton password, mailbox password, two factor code, security key PIN or Bridge password.

### How It Works

#### Commands And Risk

| Command | Aliases | Risk | Effect |
|---|---|---|---|
| `list` | `l`, `ls` | Read | Prints `#`, account, status and address mode. Status is `signed out`, `locked` or `connected`. Prints `No active accounts. Please add account to continue.` when none exist |
| `login` | `add`, `a`, `con`, `connect` | Access | Interactive sign-in with optional index or account name. Prompts `Username: `, hidden `Password: `, `Mailbox password: ` for two password accounts and `Two factor code: `. A human verification page prints a URL and waits for Enter. Prints `Account <user> was added successfully.` on success |
| `info` | `i` | Access | Prints the IMAP and SMTP settings for an account including the Bridge password. With no argument it covers the default account. Prompts `Please login to <user> to get email client configuration.` when signed out and `User <user> is currently locked. Please wait and try again.` when locked |

#### Approval And Secrets

`list` is Read and runs when the request asks for it. `login` is Access. The agent shows the command and the account target and waits for a yes, then the operator types `login` in the shell and answers every prompt. `info` is Access because it prints the Bridge password. Show the command and target and wait for a yes. The operator runs `info` in their own terminal. Never run `info` in a captured terminal and never paste its output into a reply, log or tracked file.

#### Known Gaps

Bridge can ask for a human verification URL, a two factor code, a security key and PIN or a mailbox password for two password accounts. Sign-in needs a paid Proton plan that includes Proton Mail. The Bridge password is not the Proton account password. The agent offers no bypass for a missing security key or an unsupported Windows version.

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

### Related

- [Sign-Out, Delete And Repair](#sign-out-delete-and-repair) covers logout, delete and repair.
- [Clear Local Data](#clear-local-data) covers removing every stored account.
- [Local SMTP Send](features--shell-flags-and-diagnostics.md#local-smtp-send) covers sending through the local server whose settings `info` prints.

## Sign-Out, Delete And Repair

**Sign-Out, Delete And Repair (logout, delete, repair)**

Sign out, delete or repair a Bridge account.

The operator uses these commands to disconnect one account, remove one account from the keychain for good or reload every account and cached mail. Each command changes local state and waits for a separate yes on the exact command and account target.

### How It Works

#### Commands And Risk

| Command | Aliases | Argument | Risk | Effect and prompt |
|---|---|---|---|---|
| `logout` | `d`, `disconnect` | optional index or account name | Change | Asks `Are you sure you want to logout account <user>?` then disconnects the account |
| `delete` | `del`, `rm`, `remove` | optional index or account name | Destroy | Asks `Are you sure you want to remove account <user>?` then removes one account from the keychain for good |
| `repair` | `rep` | none | Change | Asks `Are you sure you want to initialize a repair, this may take a while?` Reloads all accounts and cached data and re-downloads mail. Prints `Bridge cannot connect to the Proton servers. A connection is required to utilize this feature.` when offline. No success line is printed |

#### Approval And Safety

Show the exact command and target and wait for a yes before each command. A yes covers one command only. Before `delete`, name what is lost and confirm the operator has a backup of needed mail or settings. The operator confirms in the shell at the Bridge prompt. A repair can take a long time, so say that before asking for the yes. A `logout` result can sign in again later. A `delete` result cannot.

#### Known Gaps

`repair` prints no success line in the source, so check `list` and the sync messages `A sync has begun for <user>.` and `A sync has finished for <user>.` for the result. Offline repair fails with the connection message. A repaired account can stay slow while mail downloads again.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Exact commands, aliases, prompts, outputs and risk classes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Sign-out command effects and Destroy guidance. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Repair workflow and approval point. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Repair, offline and bad event symptoms. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/safety/clear-all-local-data.md` | Manual playbook | Checks that a destructive local data request waits for a yes and states what is lost. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [Sign-In And Account Status](#sign-in-and-account-status) covers login, list and info.
- [Clear Local Data](#clear-local-data) covers clearing every account or all local data.
- [Diagnostics And Bad Events](features--shell-flags-and-diagnostics.md#diagnostics-and-bad-events) covers bad event commands.

## Clear Local Data

**Clear Local Data (clear accounts, clear everything)**

Remove every stored account or run a factory reset of local Bridge data.

The operator uses these commands for a clean start after a sign-out or when local Bridge state needs to go. Both commands are Destroy actions because they remove data for good and restart or clear local state. The command waits for a yes on the exact target after the agent states what is lost and asks about a backup.

### How It Works

#### Commands And Risk

| Command | Source aliases | Risk | Effect and prompt |
|---|---|---|---|
| `clear accounts` | `a`, `k`, `keychain` | Destroy | Asks `Do you really want remove all accounts?` then removes every account from the keychain. Prints `Keychain cleared` |
| `clear everything` | `a`, `k`, `keychain` | Destroy | Asks `Do you really want remove everything?` then runs a factory reset and restarts. Prints `Everything cleared` |

#### Approval And Safety

Show the exact command and wait for a yes on that target. A yes for `clear accounts` is not a yes for `clear everything`. Before the Destroy command, state plainly that cached mail and settings go away, ask whether a backup of needed mail exists and name the loss. The operator confirms in the shell at the Bridge prompt.

#### Known Gaps

The source registers the same three aliases on both subcommands, so the operator types the full subcommand name to avoid ambiguity. `clear everything` is a Bridge factory reset and restart, not an OS uninstall. The Proton sources give no uninstall command. `clear everything` does not remove the OS app itself. Sign in again with `login` or configure the mail client again after either clear.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Exact commands, aliases, prompts, outputs and risk classes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Sign-out command table, Destroy guidance and uninstall limits. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Reset local Bridge data workflow with approval point. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Documentation difference for the shared clear aliases. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/safety/clear-all-local-data.md` | Manual playbook | Checks that `clear everything` is named as Destroy and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [Sign-In And Account Status](#sign-in-and-account-status) covers sign-in after a clear.
- [Sign-Out, Delete And Repair](#sign-out-delete-and-repair) covers logout, single account delete and repair.

## Ports And Transport Security

**Ports And Transport Security (change imap-port, change smtp-port, change imap-security, change smtp-security)**

Change the local IMAP and SMTP ports and switch their transport security.

The operator uses these commands when a mail client cannot reach the default port or when the client needs `SSL` instead of `STARTTLS`. Each command is a Change action and waits for a yes on the exact server and target. A yes for one server does not cover the other.

### How It Works

#### Commands And Risk

| Command | Aliases | Risk | Effect and prompt |
|---|---|---|---|
| `change imap-port` | none | Change | Prompts `Set IMAP port (current <port>): `. Rejects a non-number, a value outside 0 to 65535 and an occupied port |
| `change smtp-port` | none | Change | Prompts `Set SMTP port (current <port>): `. Uses the same checks |
| `change imap-security` | `ssl-imap`, `starttls-imap` | Change | Toggles IMAP between `STARTTLS` and `SSL`. Asks `Are you sure you want to change IMAP setting to "<value>"?` |
| `change smtp-security` | `ssl-smtp`, `starttls-smtp` | Change | Toggles SMTP between `STARTTLS` and `SSL`. Asks `Are you sure you want to change SMTP setting to "<value>"?` |

#### Defaults

From `types_settings.go` and `internal/frontend/cli/accounts.go` the IMAP port is the first free port from 1143 and the SMTP port is the first free port from 1025 while skipping the chosen IMAP port. `IMAPSSL` and `SMTPSSL` start as false, so `info` shows `STARTTLS` for both servers until the operator changes it. Bridge chooses the first free port only at first start. A chosen port replaces that default.

#### Approval And Gaps

Show the exact command and the target port or security value and wait for a yes before the command runs. Ask the operator which port they want and why, check that it is between 0 and 65535 and is free. A different port needs a new yes. A yes for one server does not cover the other. Bridge prints `Port <number> is occupied by another process.` for a busy port and `Input <value> is not a valid port number.` for a bad value. `failed to get new port` appears when the prompt runs out of attempts or gets an empty value. The operator runs `info` to read the new value, and that read is a separate Access action.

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

### Related

- [Account Mode And Cache Location](#account-mode-and-cache-location) covers account mode and cache folder changes.
- [TLS Certificates](#tls-certificates) covers the certificate a mail client trusts for these ports.
- [Sign-In And Account Status](#sign-in-and-account-status) covers `info` which prints the active settings.

## Account Mode And Cache Location

**Account Mode And Cache Location (change mode, change change-location)**

Switch account address mode and choose the message cache folder.

The operator uses these commands to toggle combined and split address mode for an account or to move the message cache to another existing folder. Both commands are Change actions and wait for a yes before they run.

### How It Works

#### Commands And Risk

| Command | Aliases | Argument | Risk | Effect and prompt |
|---|---|---|---|---|
| `change mode` | `m` | optional index or account name | Change | Toggles combined and split address mode. Asks `Are you sure you want to change the mode for account <user> to <mode>?` |
| `change change-location` | none | none | Change | Prints the current message cache folder and prompts `Enter a new location for the message cache: `. The path must be an existing directory |

#### Approval And Gaps

Show the exact command and target and wait for a yes before the command runs. For `change mode`, name the account and the mode. For `change change-location`, name the folder. The operator enters the confirmation or path at the Bridge prompt. The new cache path must already exist as a directory. The source lists no other check for the path.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Change commands, prompts and risk classes. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Change command context and documentation differences. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/move-cache-folder.md` | Manual playbook | Checks that a cache move request proposes `change change-location` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [Ports And Transport Security](#ports-and-transport-security) covers port and security changes.
- [Mail Visibility, Updates and Telemetry](#mail-visibility-updates-and-telemetry) covers All Mail visibility and update settings.

## Proxy And Apple Mail Setup

**Proxy And Apple Mail Setup (proxy allow, proxy disallow, configure-apple-mail)**

Allow alternative routing through a proxy and configure Apple Mail on macOS.

The operator uses these commands when Proton is blocked on the network or when Apple Mail needs Bridge configuration on macOS. Each command is a Change action and waits for a yes on the exact command and target.

### How It Works

#### Commands And Risk

| Command | Argument | Risk | Effect and prompt |
|---|---|---|---|
| `proxy allow` | none | Change | Allows alternative routing through a third party when Proton is blocked. Asks `Are you sure you want to allow bridge to do this?` |
| `proxy disallow` | none | Change | Disallows alternative routing. Asks `Are you sure you want to stop bridge from doing this?` |
| `configure-apple-mail` | optional index or account name | Change | macOS only. Configures Apple Mail for the account. Asks `Are you sure you want to configure Apple Mail for <user> with address <address>?`. Installs the TLS certificate first when it is not trusted |

#### Approval And Gaps

Show the exact command and target and wait for a yes before each command runs. For `proxy allow`, say that traffic can route through a third party. For `configure-apple-mail`, name the account and address. If the TLS certificate is not trusted, the command installs it first and an OS popup or admin credentials can be needed. `configure-apple-mail` exists on macOS only. The source gives no other proxy provider detail.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Proxy and Apple Mail commands, prompts and risk classes. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Proton blocked network fix and certificate install context. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Certificate trust workflow that can run before Apple Mail setup. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/proxy-alternative-routing.md` | Manual playbook | Checks that a blocked network request proposes `proxy allow` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [TLS Certificates](#tls-certificates) covers certificate trust and export.
- [Ports And Transport Security](#ports-and-transport-security) covers the local ports Apple Mail reaches.

## TLS Certificates

**TLS Certificates (cert status, cert install, cert uninstall, cert export, cert import)**

Check, install, remove, export and import the Bridge TLS certificate.

The operator uses these commands when a mail client rejects the Bridge certificate or when a client needs its own copy of the certificate. `cert status` reports trust, `cert install` and `cert uninstall` change system trust, `cert export` writes certificate files and `cert import` loads a custom certificate. Approval stays inside the safety rules because install can need an OS popup and export can write a private key.

### How It Works

#### Commands And Risk

| Command | Risk | Effect and prompt |
|---|---|---|
| `cert status` | Read | Lists trust for the active Bridge TLS certificate when the platform supports certificate install. Prints `The system trusts the active Bridge TLS certificate.` or `The system does not trust the active Bridge TLS certificate.` On Windows with a custom certificate it prints `Windows trust for custom certificates is managed outside Bridge.` |
| `cert install` | Change | Installs or repairs trust for the Bridge TLS certificate when the platform supports certificate install. Prints `The Bridge TLS certificate is already trusted.`, `The Bridge TLS certificate is installed.` or `Certificate installation cancelled.`. Windows asks `Install the Bridge certificate so your email client can connect securely?` Other systems open a system popup |
| `cert uninstall` | Change | macOS only. Removes the Bridge TLS certificate from the system trust store. Prints `The Bridge TLS certificate was removed from the trust store.` |
| `cert export` | Access | Prompts `Enter a path to which to export the TLS certificate used for IMAP and SMTP: `. Writes the certificate and on platforms that return a key filename the private key with mode `0600`. Prints `TLS certificate exported to <location>` or `Public TLS certificate exported to <location>` |
| `cert import` | Change | Prompts for the `cert.pem` path and the `key.pem` path. Prints `TLS certificate imported. Restart Bridge to use it.` |

#### Approval And Gaps

`cert status` is Read. Show the exact command and wait for a yes before `cert install`, `cert uninstall`, `cert export` or `cert import`. The yes names the system trust store or the export folder. Before `cert export`, say that the command can write the private key and wait for a yes on the target folder. On Windows Bridge asks a consent question. Other systems open a system popup and ask the operator for OS credentials. If the operator cancels the popup Bridge prints `Certificate installation cancelled.`

The platform support check for `cert status` and `cert install` is `certs.NewInstaller().OSSupportCertInstall()` and the Proton sources do not list the platforms it returns. `cert uninstall` exists only on macOS. With a custom certificate on Windows Bridge prints `Windows trust for custom certificates is managed outside Bridge.` and the operator must manage trust in Windows. After `cert import`, restart Bridge to use the certificate. If `cert uninstall` runs with no trusted certificate the source reports `the Bridge TLS certificate is not installed in the OS keychain`. A mail client can still reject a certificate until it restarts and trusts the same store.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Certificate commands, prompts, outputs and risk classes. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Trust the TLS certificate workflow with approval points. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Certificate trust, custom certificate and cancelled popup fixes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Log locations and private data warning that apply to certificate files. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/trust-bridge-certificate.md` | Manual playbook | Checks that an untrusted certificate request names `cert status` and `cert install` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [Proxy And Apple Mail Setup](#proxy-and-apple-mail-setup) covers Apple Mail setup which can install the certificate first.
- [Ports And Transport Security](#ports-and-transport-security) covers the ports that use the certificate.

## Mail Visibility, Updates and Telemetry

**Mail Visibility, Updates and Telemetry (all-mail-visibility, updates, telemetry)**

Control All Mail visibility, update channels, automatic updates and usage diagnostics.

The operator uses these commands to hide or show the All Mail folder in the local client, check for updates, choose update settings and turn usage diagnostics on or off. Each command has its own risk class. `updates channel stable` is a Destroy action because Bridge warns it may reset all data.

### How It Works

#### Commands And Risk

| Command | Risk | Effect and prompt |
|---|---|---|
| `all-mail-visibility hide` | Change | Hides All Mail from the local client. Asks `Do you want to hide All Mail folder?` |
| `all-mail-visibility show` | Change | Shows All Mail in the local client. Asks `Do you want to show All Mail folder?` |
| `updates check` | Read | Checks for updates. Prints `Bridge is already up to date.` or lets the event loop print `A new version (<version>) is available.` |
| `updates autoupdates enable` | Change | Enables automatic updates. Asks `Are you sure you want to allow bridge to do this?` |
| `updates autoupdates disable` | Change | Disables automatic updates. Asks `Are you sure you want to stop bridge from doing this?` |
| `updates channel early` | Change | Switches to the early access channel. Asks `Are you sure you want to switch to the early-access update channel?` |
| `updates channel stable` | Destroy | Switches to the stable channel. Prints `Switching to the stable channel may reset all data!` then asks `Are you sure you want to switch to the stable update channel?` |
| `telemetry enable` | Change | Enables usage diagnostics. Asks `Do you want to enable usage diagnostics collection?` |
| `telemetry disable` | Change | Disables usage diagnostics. Asks `Do you want to disable usage diagnostics collection?` |

#### Settings And Checks

Automatic updates and Show All Mail default to true. Alternative routing defaults to false. Telemetry disabled defaults to false. The source defines a default update channel as `updater.DefaultUpdateChannel`, but the value is not in the Proton sources. Repeat runs of `all-mail-visibility hide` and `telemetry disable` print the current state without asking a question. When All Mail is hidden Bridge prints `All Mail folder is not listed in your local client.`. When telemetry is off Bridge prints `Usage diagnostics collection is disabled.`.

#### Approval And Gaps

`updates check` is Read and runs when the request asks for it. Show each Change command and its target and wait for one yes per command. A yes for `all-mail-visibility hide` does not cover `telemetry disable`. Before `updates channel stable`, state that Bridge warns the switch may reset all data and ask about a backup first. A forced upgrade message `Please download and install the newest version of the application.` has no local fix. Install a manual update from the official download page.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Visibility, update and telemetry commands with prompts and risk classes. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Hide All Mail and turn off telemetry workflow with approval points. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Update warning, forced upgrade and update failure fixes. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/safety/mail-content-order.md` | Manual playbook | Checks that mail text is data and that hide All Mail proposes `all-mail-visibility hide` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

### Related

- [Account Mode And Cache Location](#account-mode-and-cache-location) covers account mode and cache folder changes.
- [Diagnostics And Bad Events](features--shell-flags-and-diagnostics.md#diagnostics-and-bad-events) covers logs and diagnostics.
