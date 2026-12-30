---
title: Proton Drive CLI Install and Authentication
description: Install the Proton Drive CLI per system, verify its SHA-512 checksum, sign in, locate stored credentials, set environment variables and sign out.
trigger_phrases:
  - "install proton drive cli"
  - "proton-drive checksum"
  - "proton drive auth login"
  - "where are proton drive credentials stored"
  - "proton drive logout"
  - "uninstall proton drive"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Drive CLI Install and Authentication

Open this page before the first sign-in, when installing the binary or when locating credentials on disk.

---

## 1. OVERVIEW

### Purpose

This guide covers install options, checksum verification, browser sign-in, credential locations, documented environment variables and local cleanup.

### When to Use

- Installing `proton-drive` on macOS, Linux, Windows or FreeBSD.
- Checking a downloaded build against the SHA-512 checksum on the installer page.
- Signing in, signing out or resetting local CLI state.
- Checking which files hold the session, cache, app data and logs.

### Core Principle

The operator signs in through the browser. The session stays in the OS secret store by default. No password goes on the command line.

### Boundaries

- **In scope**: install, checksum check, sign-in, credential storage, environment variables, sign-out and removal.
- **Out of scope**: command syntax in [`command-reference.md`](./command-reference.md) and task steps in [`drive-workflows.md`](./drive-workflows.md).

### Key Sources

- `README.md`: download link, Linux baseline build, source build, sign-in, storage and environment variables.
- `cli/src/cli/version.ts`: version output and update check.
- The [Proton Drive CLI download page](https://proton.me/download/drive/cli/index.html) lists a SHA-512 checksum for each build.

---

## 2. REQUIREMENTS

- A Proton account and browser access for sign-in.
- An OS secret store:
  - Windows: Windows Credential Manager.
  - macOS: Keychain Services.
  - Linux: libsecret, such as GNOME Keyring or KWallet.
- Supported systems in the checked release: macOS, Linux, Windows and FreeBSD. Version checked: 0.9.0.
- To build from source: Bun 1.4.5, the version in `engines.bun` of `package.json`.

---

## 3. INSTALL PER SYSTEM

### Download a Release Build

Open the [Proton Drive CLI download page](https://proton.me/download/drive/cli/index.html). Choose the build for the operating system and CPU. The Proton sources do not list the archive names, so use the names shown on that page.

- **macOS**: choose the macOS build from the download page, verify it and put `proton-drive` on `PATH`. The session store is Keychain Services.
- **Linux**: choose the Linux build for the CPU. On x64, the default build is `linux/x64`. Use `linux/x64-baseline` when the default build crashes at startup with `Illegal instruction`. The baseline build avoids AVX2 for NAS and embedded CPUs that lack it. The session store needs libsecret, such as GNOME Keyring or KWallet.
- **Windows**: choose the Windows build from the download page, verify it and put `proton-drive` on `PATH`. The session store is Windows Credential Manager.
- **FreeBSD**: choose the FreeBSD build from the download page and verify it. The Proton sources list FreeBSD as supported but do not name a FreeBSD secret store.

### Verify the SHA-512 Checksum

The download page lists a SHA-512 checksum for each build. Compute the checksum of the downloaded file and compare it with the value beside that exact build.

- macOS and FreeBSD: `shasum -a 512 <download-file>`
- Linux: `sha512sum <download-file>`
- Windows PowerShell: `Get-FileHash -Algorithm SHA512 <download-file>`

Do not run a build whose checksum does not match. The sources do not give archive extraction steps, so follow the format shown on the download page.

### Install the Binary

Put the `proton-drive` executable on `PATH`. Run `proton-drive version` to confirm the CLI and SDK versions. The command may fetch the latest release manifest with a five second timeout. It prints the installed CLI version, the SDK version and a notice when a newer release exists.

### Build From Source

From the `cli` directory of the source tree:

```bash
bun install
bun run build
```

This produces a standalone executable at `release/proton-drive` with embedded Bun. Add that directory to `PATH` or call the binary by full path. The build embeds `external-drive-sdkclijs` by default. Set `CLI_APP_VERSION_NAME` when building a fork to change the `x-pm-appversion` value. Official releases use `cli-drive`. An unmodified repackaged build may use `cli-drive-<distro>`. The README says not to use that identifier for another purpose.

---

## 4. SIGN IN

Run:

```bash
proton-drive auth login
```

The command opens a browser. Keep the terminal open until sign-in completes. The help says a different device can be used to sign in. The operator completes the sign-in. The agent never asks for or types a password, 2FA code or recovery phrase.

After a successful login the session is stored in the OS secret store or the store chosen by `PROTON_DRIVE_CREDENTIALS_STORE`. Commands that need an account fail with `You need to login first` when no session exists.

Check that sign-in worked with a Read command:

```bash
proton-drive filesystem list /
```

---

## 5. WHERE CREDENTIALS AND DATA ARE STORED

### Credentials

| `PROTON_DRIVE_CREDENTIALS_STORE` value | Location |
|---|---|
| `keychain` (default) | OS secret store under service `ch.proton.drive/drive-sdk-cli`. |
| `pass` | GPG-encrypted `pass` entry `ch.proton.drive/drive-sdk-cli/auth-session`. |
| `unsafe_file` | Plaintext `auth-session.json` in the app data folder. The README says do not use it and marks it for testing only. |

### Cache, App Data and Logs

Unless `PROTON_DRIVE_CACHE_DIR` is set:

| Purpose | macOS | Windows | Linux and Unix |
|---|---|---|---|
| Cache (`cache-crypto.sqlite`, `cache-entities.sqlite`) | `~/Library/Caches/proton-drive-cli` | `%LOCALAPPDATA%\proton-drive-cli\Cache` | `$XDG_CACHE_HOME/proton-drive-cli` or `~/.cache/proton-drive-cli` |
| App data (`clientUid.json`, `config.json`, `events.json`) | `~/Library/Application Support/proton-drive-cli` | `%LOCALAPPDATA%\proton-drive-cli\Data` | `$XDG_DATA_HOME/proton-drive-cli` or `~/.local/share/proton-drive-cli` |
| Logs (`proton-drive.log`) | `~/Library/Logs/proton-drive-cli` | `%LOCALAPPDATA%\proton-drive-cli\Logs` | `$XDG_STATE_HOME/proton-drive-cli` or `~/.local/state/proton-drive-cli` |

When `PROTON_DRIVE_CACHE_DIR` is set, cache, app data and logs all use that one directory.

---

## 6. ENVIRONMENT VARIABLES

| Variable | Purpose | Default |
|---|---|---|
| `PROTON_DRIVE_CACHE_DIR` | Single directory for cache, app data and logs. | Unset. OS paths above apply. |
| `PROTON_DRIVE_CREDENTIALS_STORE` | Session storage: `keychain` or `pass`. The data table also documents `unsafe_file` for testing only. | `keychain` |
| `PROTON_DRIVE_LOG_LEVEL` | Minimum log level written by the telemetry stack: `DEBUG`, `INFO`, `WARNING` or `ERROR`. | `DEBUG` |
| `CLI_APP_VERSION_NAME` | Build-time value for the `x-pm-appversion` header. | `external-drive-sdkclijs` for a local build. Official builds use `cli-drive`. |

The sources document no other environment variables for this tool.

---

## 7. SIGN OUT AND REMOVAL

### Sign Out

```bash
proton-drive auth logout
```

This signs out and clears local credentials and caches.

### Reset Local State

The README says to stop the CLI first. Then remove the cache, app data and log directories listed above, or remove the single directory named by `PROTON_DRIVE_CACHE_DIR`. To remove the session from the secret store, delete the entry under service `ch.proton.drive/drive-sdk-cli`, or the `pass` entry `ch.proton.drive/drive-sdk-cli/auth-session` when using `pass`.

### Uninstall

The Proton sources document no installer, package manager uninstall command or uninstaller. Remove the `proton-drive` binary from `PATH`, remove the local data directories and remove the stored credential by the locations above. Local removal does not delete anything in the Proton account.

---

## 8. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): every command and flag.
- [`drive-workflows.md`](./drive-workflows.md): end-to-end tasks.
- [`troubleshooting.md`](./troubleshooting.md): login and install faults.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared secret rules.
