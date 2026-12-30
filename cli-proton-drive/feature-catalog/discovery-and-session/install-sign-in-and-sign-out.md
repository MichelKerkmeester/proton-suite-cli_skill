---
title: "Install, Sign-in and Sign-out"
description: "Installs and verifies the binary, signs in through the browser and signs out or resets local credentials and caches."
trigger_phrases:
  - "Install, Sign-in and Sign-out"
  - "install proton drive cli"
  - "proton-drive checksum"
  - "proton drive auth login"
  - "proton drive logout"
version: 1.0.1.0
---

# Install, Sign-in and Sign-out (proton-drive auth login / logout)

## 1. OVERVIEW

Installs and verifies the binary, signs in through the browser and signs out or resets local credentials and caches.

The operator signs in through the browser and the session stays in the OS secret store by default. The agent never asks for or types a password, 2FA code or recovery phrase.

---

## 2. HOW IT WORKS

### What the user gets

The install guide covers macOS, Linux, Windows and FreeBSD. The Proton Drive CLI download page lists a SHA-512 checksum for each build. Compute the checksum with `shasum -a 512 <download-file>` on macOS or FreeBSD, `sha512sum <download-file>` on Linux or `Get-FileHash -Algorithm SHA512 <download-file>` in Windows PowerShell and compare it with the value beside that exact build. Do not run a build whose checksum does not match. Put the `proton-drive` executable on `PATH` and check it with `proton-drive version`.

A source build runs `bun install` and `bun run build` from the `cli` directory and produces a standalone executable at `release/proton-drive`. Official builds use the `x-pm-appversion` value `cli-drive`.

To sign in, `proton-drive auth login` opens a browser and the operator completes the sign-in. Keep the terminal open until sign-in completes. The help says another device can be used to sign in. After login the session is stored in the selected credential store. Check sign-in with `proton-drive filesystem list /`.

`proton-drive auth logout` signs out and clears local credentials and caches. Reset local state by stopping the CLI and removing the cache, app data and log directories or the single directory named by `PROTON_DRIVE_CACHE_DIR`. Remove the session entry from the secret store under service `ch.proton.drive/drive-sdk-cli`, or the `pass` entry `ch.proton.drive/drive-sdk-cli/auth-session`. The sources document no installer or uninstaller. Remove the binary from `PATH` and the local data and credentials by hand.

Credentials default to the OS secret store under service `ch.proton.drive/drive-sdk-cli`. `PROTON_DRIVE_CREDENTIALS_STORE=pass` uses the GPG-encrypted `pass` entry `ch.proton.drive/drive-sdk-cli/auth-session`. `unsafe_file` writes plaintext `auth-session.json` in the app data folder, is marked for testing only and should not be used. The other environment variables are `PROTON_DRIVE_CACHE_DIR`, `PROTON_DRIVE_LOG_LEVEL` and the build-time `CLI_APP_VERSION_NAME`.

### Commands and risk

| Command | Risk | Notes |
|---|---|---|
| `proton-drive auth login` | Access | Opens a browser. The operator signs in. No password option exists on the command line. |
| `proton-drive auth logout` | Change | Signs out and clears local credentials and caches. |
| `shasum -a 512 <download-file>` or `sha512sum <download-file>` or `Get-FileHash -Algorithm SHA512 <download-file>` | Read | Local checksum check against the download page. |
| `proton-drive version` | Read | Confirms the installed CLI and SDK versions. |

### Approval point

`auth login` is Access. Show the command and wait for a yes before running it. The operator signs in through the browser and controls the password, 2FA code and recovery phrase. `auth logout` is Change. Show the exact command and wait for a yes.

### Known gaps

The sources document no headless sign-in flow. On a headless host or over SSH the browser helper fails silently when no GUI is available and the source does not print a URL. The Proton sources list FreeBSD as supported but do not name a FreeBSD secret store. The download page shows archive formats and the sources give no extraction steps. `unsafe_file` is for testing only.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/install-and-auth.md` | Shared | Install per system, checksum, sign-in, credential storage, environment variables, sign-out and removal |
| `cli-proton-drive/references/command-reference.md` | Shared | `auth login` and `auth logout` syntax and risk classes |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Login failures and headless sign-in limits |
| `cli-proton-drive/ROUTER.md` | Handler | Selects the install and auth reference |
| `shared/references/safety-and-privacy.md` | Shared | Access and Change approval rules and secret handling |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/intent-routing/install-and-sign-in.md` | Manual playbook | Routes an install and sign-in request and checks the commands and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Discovery and Session
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `discovery-and-session/install-sign-in-and-sign-out.md`

Related references:
- [help-version-and-options.md](help-version-and-options.md) - help, version and global options
- [../filesystem/browse-and-organize.md](../filesystem/browse-and-organize.md) - the sign-in check listing command
