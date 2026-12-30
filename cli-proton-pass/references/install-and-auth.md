---
title: Proton Pass Install and Authentication
description: Install pass-cli on each system, verify the SHA-256 hash, sign in, find credential storage and manage environment variables.
trigger_phrases:
  - "install proton pass cli"
  - "pass-cli checksum"
  - "proton pass login"
  - "proton pass credential storage"
  - "proton pass logout"
  - "pass-cli environment variables"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Pass Install and Authentication

Install `pass-cli`, check the binary hash, sign the operator in and find where the tool keeps session data and keys. The Proton sources describe version 2.8.2.

---

## 1. OVERVIEW

### Purpose

Covers installation on macOS, Linux and Windows, the SHA-256 checksum check, sign-in with web login and tokens, credential storage, documented environment variables and sign-out. It also states what the sources do not say about uninstall.

### When to Use

- The operator asks to install or update `pass-cli`.
- You need to verify a downloaded binary against `versions.json`.
- The operator asks how to sign in or how agent tokens work.
- You need to find where credentials, keys or settings live.
- You need the name and effect of an environment variable.

### Boundaries

- **In scope**: install steps from `get-started/installation.md`, hashes and URLs from `versions.json`, sign-in from `login.md` and `agent.md`, storage and environment variables from `configuration.md` and the command docs.
- **Out of scope**: command flags and risk classes belong in [command-reference.md](./command-reference.md). Tasks and approval points belong in [pass-workflows.md](./pass-workflows.md). Documentation differences belong in [troubleshooting.md](./troubleshooting.md).

### Key Sources

- `get-started/installation.md` and `get-started/configuration.md` in the Proton docs: install steps, checksums, storage and environment variables.
- `commands/login.md`, `commands/agent.md`, `commands/personal-access-token.md` and `commands/ssh-agent.md` in the Proton docs: sign-in and token flows.
- The version listing, [versions.json](https://proton.me/download/pass-cli/versions.json): version 2.8.2 URLs and SHA-256 hashes.
- `pass-cli --help` 2.8.2: confirmed flags and commands.

---

## 2. INSTALL

### macOS and Linux

The docs give an install script:

```bash
curl -fsSL https://proton.me/download/pass-cli/install.sh | bash
```

The script detects the OS and architecture, downloads the latest stable release, verifies binary integrity, installs to a directory in `PATH` or prompts to add it and checks system dependencies. The docs list `curl` and `jq` as dependencies for macOS and Linux.

Homebrew is also documented:

```bash
brew install protonpass/tap/pass-cli
brew update
brew upgrade proton-pass-cli
```

The install command names `pass-cli` and the upgrade command names `proton-pass-cli`. The docs do not explain the different names. Check the installed formula name before you upgrade. The docs say Homebrew installs cannot use `pass-cli update` or release track switching.

Custom install directory:

```bash
export PROTON_PASS_CLI_INSTALL_DIR=/custom/path
curl -fsSL https://proton.me/download/pass-cli/install.sh | bash
```

Beta channel:

```bash
export PROTON_PASS_CLI_INSTALL_CHANNEL=beta
curl -fsSL https://proton.me/download/pass-cli/install.sh | bash
```

The docs say the install channel sets the release track for manual installs. Package manager installs cannot switch tracks.

### Windows

The docs give a PowerShell install:

```powershell
Invoke-WebRequest -Uri https://proton.me/download/pass-cli/install.ps1 -OutFile install.ps1; .\install.ps1
```

Custom install directory:

```powershell
$env:PROTON_PASS_CLI_INSTALL_DIR="C:\custom\path"; .\install.ps1
```

Beta channel:

```powershell
$env:PROTON_PASS_CLI_INSTALL_CHANNEL="beta"; .\install.ps1
```

The docs list no extra dependencies for Windows.

If PowerShell blocks the script, the docs give this check and fix:

```powershell
Get-ExecutionPolicy
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine
```

The docs say to restore the original policy after install. The supported Windows architecture is x86_64. The supported macOS architectures are x86_64 and arm64. The supported Linux architectures are x86_64 and aarch64.

### Manual Install and Version Check

The docs point to the version listing at [versions.json](https://proton.me/download/pass-cli/versions.json). Download the listing, download the binary for the platform, verify the SHA-256 hash, run `chmod +x pass-cli` on Unix and move the binary to a directory in `PATH`. Then check the version:

```bash
pass-cli --version
```

On Windows the docs use `pass-cli.exe --version`. The default install directory is not documented.

---

## 3. VERIFY CHECKSUM

The [versions.json](https://proton.me/download/pass-cli/versions.json) listing names version 2.8.2 and gives these SHA-256 hashes:

| Platform | Architecture | File | SHA-256 hash |
|---|---|---|---|
| macOS | aarch64 | [pass-cli-macos-aarch64](https://proton.me/download/pass-cli/2.8.2/pass-cli-macos-aarch64) | `2b1d382eb991326ade5fe34ce636e3f039332f9f50b0f5c16263633f47bbcdc9` |
| macOS | x86_64 | [pass-cli-macos-x86_64](https://proton.me/download/pass-cli/2.8.2/pass-cli-macos-x86_64) | `f269a7097bb7564f7b5fd00871a12a60791fba5af113d8e47c952531b544b5cc` |
| Linux | aarch64 | [pass-cli-linux-aarch64](https://proton.me/download/pass-cli/2.8.2/pass-cli-linux-aarch64) | `ea1b91740b65e153b5bda44b1b30fab7a8a98af8be24c290cb2fcd688918e1b1` |
| Linux | x86_64 | [pass-cli-linux-x86_64](https://proton.me/download/pass-cli/2.8.2/pass-cli-linux-x86_64) | `c23dd5acb5acbc66a6a19741c2e3f36080e949c2e753e23ecf4ced95b8cbe555` |
| Windows | x86_64 | [pass-cli-windows-x86_64.zip](https://proton.me/download/pass-cli/2.8.2/pass-cli-windows-x86_64.zip) | `56601543582d0b8bc60f2296975b0b03b0f5a3df73eff6c4bbe84be3cfac7bc4` |

Compute the hash of the downloaded file and compare it with the row for that platform and architecture. The docs name `sha256sum` for Linux. On macOS use your system SHA-256 tool. The docs give no Windows hash command. If the hash differs, do not run the binary.

---

## 4. SIGN IN

### Web Login

Run:

```bash
pass-cli login
```

The tool prints a URL. The operator opens the URL and completes the flow in a browser. The docs say web login supports every Proton login flow, including SSO, two-factor authentication and hardware security keys. After authentication the docs describe an extra password step when the account requires one, initial setup that creates a default vault named `Personal` when none exists and a permission check.

For an extra password the docs give three routes in this order:

1. `PROTON_PASS_EXTRA_PASSWORD` as a direct value.
2. `PROTON_PASS_EXTRA_PASSWORD_FILE` as a path to a file that holds the value.
3. An interactive prompt.

The docs say the tool allows three attempts before it logs out. The operator types the extra password. The agent never types it.

### Personal Access Token Login

The binary help lists one flag:

```bash
pass-cli login --pat <PAT>
```

The help gives the token format as `pst_<token>::<key>`. The docs also document the environment variable `PROTON_PASS_PERSONAL_ACCESS_TOKEN`:

```bash
read -rs PROTON_PASS_PERSONAL_ACCESS_TOKEN && export PROTON_PASS_PERSONAL_ACCESS_TOKEN
pass-cli login
```

A token on the command line stays in shell history and the process list. The docs recommend the environment variable for CI and automation. The docs also show `--personal-access-token`, which binary help 2.8.2 does not list. Use the environment variable.

Create a token with `pass-cli personal-access-token create --name <NAME> --expiration <EXPIRATION>`. The token string appears once per docs. The operator stores it. Grant access after creation with `pass-cli personal-access-token access grant`. PAT sessions last 2 hours and cannot use a session lock per docs.

### Agent Token Login

Prefer an agent token over a full account login when an AI agent or automation reads or changes items. An agent is a personal access token with audit logging. The docs say agent sessions last 2 hours and cannot use a session lock.

1. The operator creates the agent: `pass-cli agent create my-agent --expiration 1m --vault "Work"`.
2. The token appears once. The operator stores it and never pastes it into the conversation.
3. If no vault was named at creation, the operator grants access: `pass-cli agent access grant my-agent --vault-name "Work" --role viewer`. The default role is `viewer`. Use `editor` or `manager` only when the task needs it.
4. The agent uses its own session directory, for example `export PROTON_PASS_SESSION_DIR="/tmp/pass-agent-my-agent"`.
5. The operator sets `PROTON_PASS_PERSONAL_ACCESS_TOKEN` in the agent environment. The agent runs `pass-cli login`.
6. The agent sets `PROTON_PASS_AGENT_REASON` for audited commands. The docs list `item view`, `item create`, `item update`, `item trash`, `item untrash`, `item move` and `vault update`. The value must be non-empty and at most 300 characters. The docs say the reason is encrypted and stored in the audit log.
7. The operator reviews the log with `pass-cli agent monitor my-agent`. The docs say `NAME` is required when logged in as a user account and optional when logged in as the agent.

Whether `run` and `inject` require `PROTON_PASS_AGENT_REASON` is not stated in the docs.

### Token Summary

| Credential | Created by | Output | Lifetime per docs | Session lock |
|---|---|---|---|---|
| Web session | `pass-cli login` | Browser flow | Not documented | Supported |
| Personal access token | `pass-cli personal-access-token create` | Token string once | 2 hours per session. Token has its own expiry. | Not supported |
| Agent token | `pass-cli agent create` | Token string once | 2 hours per session. Token has its own expiry. | Not supported |

---

## 5. CREDENTIAL STORAGE

### Session Directory

The docs give these default session directories:

| System | Default session directory |
|---|---|
| macOS | `$HOME/Library/Application Support/proton-pass-cli/.session/` |
| Linux | `$HOME/.local/share/proton-pass-cli/.session/` |
| Windows | Not documented |

Override with `PROTON_PASS_SESSION_DIR`. The agent workflow in the docs recommends a separate session directory per agent so it does not overwrite an existing session.

### Encryption Key Storage

The key storage backend is controlled by `PROTON_PASS_KEY_PROVIDER`. The docs name three values:

| Value | Storage | Notes from docs |
|---|---|---|
| `keyring` or unset | OS credential store | Default. macOS Keychain. Linux kernel keyring. Windows Credential Manager. |
| `fs` | `<session-dir>/local.key` | File mode `0600`. Plaintext key on disk beside encrypted data. Survives reboot. |
| `env` | `PROTON_PASS_ENCRYPTION_KEY` | Must be set and non-empty. Value is hashed with SHA256 to make the key. |

On Linux the default is the kernel keyring. Set `PROTON_PASS_LINUX_KEYRING=dbus` to use the D-Bus Secret Service instead. The docs say the kernel keyring clears secrets on system reboot. The D-Bus option persists across reboots and requires D-Bus. If the Secret Service is locked or missing, the CLI fails instead of falling back.

If the OS keyring is unavailable, the docs say to log out with `pass-cli logout --force`, set `PROTON_PASS_KEY_PROVIDER=fs` and sign in again. For containers the docs name `fs` as the option because the kernel secret service is not reachable. Changing key storage after sign-in requires a logout first.

---

## 6. ENVIRONMENT VARIABLES

| Variable | Effect | Source in the Proton docs |
|---|---|---|
| `PROTON_PASS_PERSONAL_ACCESS_TOKEN` | Personal access token or agent token for `pass-cli login`. | `configuration.md`, `login.md`, `agent.md` |
| `PROTON_PASS_AGENT_REASON` | Reason for audited agent commands. Non-empty, at most 300 characters. | `agent.md` |
| `PROTON_PASS_SESSION_DIR` | Override the session directory. | `configuration.md` |
| `PROTON_PASS_KEY_PROVIDER` | Key backend: `keyring`, `fs` or `env`. | `configuration.md`, `faq.md`, `troubleshoot.md` |
| `PROTON_PASS_ENCRYPTION_KEY` | Key value when `PROTON_PASS_KEY_PROVIDER=env`. | `configuration.md` |
| `PROTON_PASS_LINUX_KEYRING` | Linux keyring backend: `kernel` default or `dbus`. | `configuration.md`, `troubleshoot.md` |
| `PROTON_PASS_EXTRA_PASSWORD` | Proton Pass extra password. The operator sets it. | `login.md` |
| `PROTON_PASS_EXTRA_PASSWORD_FILE` | Path to a file that holds the extra password. | `login.md` |
| `PROTON_PASS_SSH_KEY_PASSWORD` | SSH key passphrase as plain text. | `item.md` |
| `PROTON_PASS_SSH_KEY_PASSWORD_FILE` | Path to a file with the SSH key passphrase. | `item.md` |
| `PROTON_PASS_SSH_DAEMON_PIDFILE` | PID file path when `--pid-file` is not given. | `ssh-agent.md` |
| `PASS_LOG_LEVEL` | Log level: `trace`, `debug`, `info`, `warn`, `error`, `off`. Logs go to stderr. | `configuration.md` |
| `PROTON_PASS_DISABLE_TELEMETRY` | Disable telemetry. Docs say the variable presence disables it and clears saved telemetry. | `faq.md` |
| `PROTON_PASS_NO_UPDATE_CHECK` | Set to `1` to disable automatic update checks. | `update.md` |
| `PROTON_PASS_CLI_INSTALL_DIR` | Custom install directory for the install script. | `installation.md` |
| `PROTON_PASS_CLI_INSTALL_CHANNEL` | Install channel such as `beta` for the install script. | `installation.md` |
| `HTTP_PROXY` and `HTTPS_PROXY` | Proxy support improved in changelog 2.4.2. Exact behavior is not documented. | `CHANGELOG.md` |

The binary help does not list environment variables. The docs are the source for this table.

---

## 7. SIGN OUT AND UNINSTALL

### Sign Out

```bash
pass-cli logout
```

The docs say logout invalidates the session on the server, removes the local encryption key from the keyring or filesystem and deletes local session data. If remote logout fails, use:

```bash
pass-cli logout --force
```

The docs warn that a forced logout leaves the session listed on the account active sessions page. After logout, `pass-cli info` should report that authentication is required.

### Uninstall

The docs give no uninstall procedure and binary help 2.8.2 has no uninstall command. What is known from the sources:

- The binary was placed in the install directory chosen at install time. The default install directory is not documented.
- A manual install can be removed by deleting that binary. The docs do not name a supported removal command.
- A Homebrew install is managed by Homebrew. The docs do not give an uninstall command.
- After `pass-cli logout`, the session directory can be removed if local session data is not wanted. Its default path is in section 5.
- Keyring removal is handled by the operating system credential store. The exact procedure is not documented.

Do not guess an uninstall path or delete a directory that the operator has not named.

---

## 8. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): every command, flag and risk class.
- [`pass-workflows.md`](./pass-workflows.md): install, sign-in and agent tasks with checks.
- [`troubleshooting.md`](./troubleshooting.md): keyring, login and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): secret handling rules.
- [`SKILL.md`](../SKILL.md): packet rules and quick reference.
