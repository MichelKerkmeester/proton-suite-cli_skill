---
title: Proton Mail Export Install and Sign-In
description: Install proton-mail-export-cli on macOS, Linux or Windows, verify the download, sign in at the prompts and remove the tool.
trigger_phrases:
  - "install proton mail export"
  - "proton mail export download"
  - "proton mail export sign in"
  - "proton mail export checksum"
  - "proton mail export uninstall"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Export Install and Sign-In

Set up the official export tool on a supported system and let the operator sign in at the terminal. Keep every secret out of flags and environment variables.

---

## 1. OVERVIEW

### Purpose

Gives the supported systems, official download links, checksum check, first sign-in prompts, credential storage facts, sign-out and uninstall steps for `proton-mail-export-cli`. Also lists the environment variables that the source reads.

### When to Use

- You need to install the tool on a new machine.
- You need to verify a downloaded archive.
- You need to know how sign-in works or where credentials live.
- You need to sign out or remove the tool.

### Boundaries

- **In scope**: official downloads, supported systems, checksum check, sign-in, environment variables, sign-out and uninstall.
- **Out of scope**: flags and exit codes belong in [command-reference.md](./command-reference.md). End-to-end tasks belong in [export-workflows.md](./export-workflows.md).

### Key Sources

- [Proton Mail Export support page](https://proton.me/support/proton-mail-export-tool): availability, supported systems and download links.
- `cli/bin/main.cpp` in the Proton repository: sign-in prompts, retry count, environment variables and default folders.
- `README.md` in the Proton repository: build layout only. It gives no install steps for end users.

---

## 2. SUPPORTED SYSTEMS AND DOWNLOADS

The support page says the tool is available for everyone. The supported systems are:

- Windows 10
- macOS 10.15 on Intel
- macOS 11.0 on Apple Silicon
- Ubuntu 20.04

Official downloads from the Proton support page:

| System | Archive | Link |
|---|---|---|
| macOS | `proton-mail-export-cli-macos.zip` | [Download macOS archive](https://proton.me/download/export-tool/proton-mail-export-cli-macos.zip) |
| Linux | `proton-mail-export-cli-linux_x86_64.tar.gz` | [Download Linux archive](https://proton.me/download/export-tool/proton-mail-export-cli-linux_x86_64.tar.gz) |
| Windows | `proton-mail-export-cli-windows_x86_64.zip` | [Download Windows archive](https://proton.me/download/export-tool/proton-mail-export-cli-windows_x86_64.zip) |

The Proton sources do not describe the archive contents, an installer or a package manager command. Extract the archive with your system archive tool and use the binary named `proton-mail-export-cli`.

---

## 3. CHECKSUM CHECK

The source and the support page list no checksum value. Do not invent one. Get the official SHA-256 value from Proton and compare it with the local file before you extract it.

macOS:

```bash
shasum -a 256 proton-mail-export-cli-macos.zip
```

Ubuntu:

```bash
sha256sum proton-mail-export-cli-linux_x86_64.tar.gz
```

Windows PowerShell:

```powershell
Get-FileHash .\proton-mail-export-cli-windows_x86_64.zip -Algorithm SHA256
```

Treat a missing official checksum as a risk to report to the operator. Verify the download came from the official Proton link above.

---

## 4. FIRST RUN AND SIGN-IN

Run the help check after install:

```bash
proton-mail-export-cli --help
```

The source prints a banner with the version and support link, then it checks for a new version. After that the sign-in sequence runs when the command needs the account.

| Step | Prompt from the source | Who enters it |
|---|---|---|
| 1 | `Username` | Operator types the account email |
| 2 | `Password` | Operator types the password, echo off |
| 3 | `Enter the code from your authenticator app` | Operator types the TOTP code when 2FA is on |
| 4 | `Mailbox Password` | Operator types the mailbox password in two password mode |
| 5 | Human verification URL and `Press ENTER to continue` | Operator completes the browser challenge and presses ENTER |

The source allows three login attempts before it fails with `Failed to login: Max attempts reached`. The agent never types, asks for or stores any secret. The operator types every secret at the prompt.

Never use `-p`, `-m` or `-t`. Never set `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD` or `ET_TOTP_CODE`. The command line stays in shell history and the process list. Environment values stay in the environment of the process.

---

## 5. CREDENTIAL STORAGE AND SIGN-OUT

The CLI source creates an in-process session and reads the username and secrets to sign in. It shows no credential file, keychain item, token store or saved-login path. No persistent login is documented. Treat the sign-in as valid for that process only.

The source has no sign-out or logout command. End the process to end the session. Ctrl+C asks the tool to exit as soon as possible. The source has no separate account sign-out action.

---

## 6. ENVIRONMENT VARIABLES

| Variable | Risk class | Use |
|---|---|---|
| `ET_OPERATION` | Change | Set the operation to exact lowercase `backup` or `restore`. |
| `ET_DIR` | Change | Set the restore backup folder. The backup code ignores it. Use `-d` for backup. |
| `ET_USER_EMAIL` | Read | Set the account email. |
| `ET_USER_PASSWORD` | Access | Never set. It holds a secret. The operator types the password at the prompt. |
| `ET_USER_MAILBOX_PASSWORD` | Access | Never set. It holds a secret. The operator types the mailbox password at the prompt. |
| `ET_TOTP_CODE` | Access | Never set. It holds a secret. The operator types the TOTP code at the prompt. |
| `ET_TELEMETRY_OFF` | Read | Disable anonymous telemetry when the variable is present. |

Command line options win over environment variables. Non-empty environment variables win over prompts.

---

## 7. DEFAULT FOLDERS

- macOS output folder: `~/Downloads/proton-mail-export-cli`
- Other systems: the folder that holds the executable, with the working directory as the intended fallback
- Logs: `<output folder>/logs`
- Backup files: EML files with JSON metadata in the folder chosen by `-d` or the prompt

An EML backup is not encrypted. Store it only on encrypted storage with restricted access. Never store it in this public repository, on an unencrypted disk or in a public cloud share.

---

## 8. UNINSTALL

The tool ships no installer or uninstall command.

1. Remove the binary you placed on the system.
2. Review the default output folder and any backup folders you chose.
3. Remove logs only after you confirm you no longer need them.
4. Move or keep backups before you remove their folder. A backup is mail data, not program data.

No sign-out command exists. Confirm no export process is still running before you remove files.
