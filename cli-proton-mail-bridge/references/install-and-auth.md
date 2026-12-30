---
title: Proton Mail Bridge Install and Sign-In
description: Install Bridge on Linux, macOS and Windows, check its signature, sign in, find stored files, set environment variables and sign out.
trigger_phrases:
  - "install proton mail bridge"
  - "proton mail bridge sign in"
  - "protonmail-bridge login"
  - "bridge keychain"
  - "bridge environment variables"
  - "uninstall proton mail bridge"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Bridge Install and Sign-In

Use this when Bridge is not set up yet or when the operator needs to know where its files and credentials live. It covers version 3.27.3 and the sources listed below.

---

## 1. OVERVIEW

### Purpose

A safe setup path for Bridge on each supported system, with the sign-in steps the operator performs and the exact file locations Bridge uses. The agent never types a password, a two factor code, a mailbox password or a security key PIN.

### When to Use

- The operator asks how to install or remove Bridge.
- Bridge is installed but no account is connected.
- The operator asks where Bridge stores settings, mail cache or credentials.
- A script needs to know the documented environment variables.

### Key Sources

- `README.md`: launcher signature check, keychain requirement, folder and file tables and environment variables.
- `internal/frontend/cli/accounts.go` and `internal/frontend/cli/frontend.go`: sign-in prompts and account commands.
- The Bridge changelog: 3.27.2 keyring support and 3.27.3 Windows certificate support.
- [Proton Mail Bridge download page](https://proton.me/mail/bridge): official download.

---

## 2. REQUIREMENTS

- A paid Proton plan that includes Proton Mail.
- A supported keychain or password manager. macOS and Windows use the native credential managers. Linux uses the `secret-service` freedesktop.org API, such as Gnome Keyring or `pass`. Version 3.27.2 added support for the `oo7` keyring service.
- The official download from [proton.me/mail/bridge](https://proton.me/mail/bridge). Do not use a third party build.

On Linux, Bridge prints this message when it cannot find a supported password manager: `Proton Mail Bridge is not able to detect a supported password manager (secret-service or pass). Please install and set up a supported password manager and restart the application.`

---

## 3. INSTALL PER SYSTEM

The Proton sources give no package manager commands. Use the official download page and its installer for the system. The launch paths below come from the Proton support page.

### Linux

- Binary name: `protonmail-bridge`.
- Launch with `protonmail-bridge --cli`.
- The bitness, package format and install prefix are not documented in the Proton sources.

### macOS

- App folder: `/Applications/Proton Mail Bridge.app`.
- Launch the shell with `'/Applications/Proton Mail Bridge.app/Contents/MacOS/Proton Mail Bridge' --cli`.
- macOS uses the native credential manager.
- The support page prints an en dash before `c` in its macOS command. That copy fails. Type `--cli` with two ASCII hyphens.

### Windows

- Executable path: `%programfiles%\Proton AG\Proton Mail Bridge\proton-bridge.exe`.
- Launch the shell with `"%programfiles%\Proton AG\Proton Mail Bridge\proton-bridge.exe" --cli`.
- Windows uses the native credential manager.
- Version 3.27.3 added native TLS certificate installation support on Windows and a reminder for existing users to install the Bridge certificate.

---

## 4. LAUNCHER AND CHECKSUM CHECK

The README describes the official distribution as a launcher plus the app.

- The launcher sits in a protected area that needs admin rights to change.
- The launcher verifies the app files with a signature check that uses a hardcoded public key.
- App files sit in normal user space and are signed by Proton's private key. This lets the app update itself without a password prompt.

The Proton sources name no checksum file, hash value or checksum command. Do not invent one. Verify the download comes from the official Proton page and rely on the launcher signature check described above.

---

## 5. SIGN-IN

The shell is interactive. The operator runs `login` and answers every prompt.

1. Launch Bridge with `--cli`.
2. The operator types `login` and can add an index or account name after it.
3. Bridge asks `Username: `. The operator types the Proton account address.
4. Bridge asks `Password: ` with hidden input. The operator types the Proton account password.
5. Bridge may print `Human Verification requested. Please open the URL below in a browser and press ENTER when the challenge has been completed.` The operator completes it in a browser and presses Enter.
6. If two factor is on, Bridge asks `Two factor code: `. A security key account may open a browser flow or ask `Security key PIN`. With both methods Bridge asks `Do you want to use a security key for Two-factor authentication?`.
7. A two password account asks `Mailbox password: ` with hidden input. A single password account uses the first password.
8. On success Bridge prints `Account <user> was added successfully.`

The login command is an Access action. The operator owns the sign-in. The agent never asks for or types any of these secrets.

### Check the Connection

Run `list` after sign-in. A connected account shows `connected`. Other states are `signed out` and `locked`. A locked account prints `User <user> is currently locked. Please wait and try again.` when you ask for its settings.

### Read the Client Settings

The operator runs `info` to see the local IMAP and SMTP settings. The output includes the Bridge password, so never run `info` in a captured terminal and never paste its output into a tracked file. The settings show:

- Address and port for IMAP and SMTP.
- Username and Bridge password.
- Security value `STARTTLS` or `SSL` for each server.

The Bridge password is not the Proton account password. Treat it as a secret.

---

## 6. WHERE CREDENTIALS AND FILES LIVE

Bridge uses the OS keychain to protect its vault. The README lists these folders:

| Data | Windows | macOS | Linux | Linux with XDG |
|---|---|---|---|---|
| Config | `%APPDATA%\protonmail\bridge-v3` | `~/Library/Application Support/protonmail/bridge-v3` | `~/.config/protonmail/bridge-v3` | `$XDG_CONFIG_HOME/protonmail/bridge-v3` |
| Cache | `%LOCALAPPDATA%\protonmail\bridge-v3` | `~/Library/Caches/protonmail/bridge-v3` | `~/.cache/protonmail/bridge-v3` | `$XDG_CACHE_HOME/protonmail/bridge-v3` |
| Data | `%APPDATA%\protonmail\bridge-v3` | `~/Library/Application Support/protonmail/bridge-v3` | `~/.local/share/protonmail/bridge-v3` | `$XDG_DATA_HOME/protonmail/bridge-v3` |
| Temp | `%LOCALAPPDATA%\Temp` | `$TMPDIR` when non-empty, else `/tmp` | `$TMPDIR` when non-empty, else `/tmp` | `$TMPDIR` when non-empty, else `/tmp` |

The README lists these files:

| File | Base folder | Path |
|---|---|---|
| Bridge lock file | cache | `bridge.lock` |
| Bridge GUI lock file | cache | `bridge-gui.lock` |
| Vault | config | `vault.enc` |
| gRPC server config | config | `grpcServerConfig.json` |
| gRPC client config | config | `grpcClientConfig_<id>.json` |
| gRPC Focus server config | config | `grpcFocusServerConfig.json` |
| Logs | data | `logs` |
| Gluon database | data | `gluon/backend/db` |
| Gluon messages | data | `gluon/backend/store` |
| Update files | data | `updates` |
| Sentry cache | data | `sentry_cache` |
| macOS and Linux file socket | temp | `bridge{4_DIGITS}` |

Credential values live in the OS keychain or supported password manager. `vault.enc` is the encrypted vault in the config folder. Keep the keychain unlocked for Bridge to start.

Logs can hold sensitive data. `--log-imap` and `--log-smtp` write decrypted traffic to logs. Treat log files as private data.

---

## 7. ENVIRONMENT VARIABLES

The README documents these variables. None of them is a normal runtime login credential.

| Variable | Purpose |
|---|---|
| `APP_VERSION` | Set the Bridge app version during testing or building |
| `PROTONMAIL_ENV` | Set to `dev` to turn off Sentry crash reporting |
| `VERBOSITY` | Set the log level during test time and for the makefile |
| `TEST_ENV` | Integration testing only. Set the environment to `fake` or `live` |
| `TEST_ACCOUNTS` | Integration testing only. Path to a JSON file with configured accounts |
| `TAGS` | Integration testing only. Build tags for tests |
| `FEATURES` | Integration testing only. Feature folder, file or scenario to test |

The Proton sources document no environment variable for a Proton password or a Bridge password.

---

## 8. SIGN-OUT AND UNINSTALL

### Sign-Out Commands

| Command | Risk | Effect |
|---|---|---|
| `logout` | Change | Disconnects one account. Asks for confirmation. The operator can sign in again |
| `delete` | Destroy | Removes one account from the keychain for good. Asks for confirmation |
| `clear accounts` | Destroy | Removes every account from the keychain for good. Prints `Keychain cleared` |
| `clear everything` | Destroy | Runs a factory reset, prints `Everything cleared` and restarts Bridge |

Before a Destroy command, name what is lost and confirm the operator has a backup of any needed mail or settings.

### Uninstall

The Proton sources give no uninstall command or system uninstall procedure. `clear everything` is a Bridge factory reset and restart, not an OS uninstall. The folder tables in Section 6 show where Bridge keeps its files. Use the system package or app removal process only after the operator confirms and never delete files without approval.

---

## 9. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): every command, flag and risk class.
- [`bridge-workflows.md`](./bridge-workflows.md): setup and maintenance tasks.
- [`troubleshooting.md`](./troubleshooting.md): keychain, sign-in and certificate fixes.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared secret and approval rules.
