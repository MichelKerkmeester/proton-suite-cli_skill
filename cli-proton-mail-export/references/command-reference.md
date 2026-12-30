---
title: Proton Mail Export Command Reference
description: Exact flags, environment variables, prompts, default folders and exit codes of proton-mail-export-cli, each with a risk class.
trigger_phrases:
  - "proton-mail-export-cli flags"
  - "proton mail export command"
  - "proton mail export environment variables"
  - "proton mail export exit codes"
  - "proton mail export prompts"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Export Command Reference

Check an option, prompt or exit code here before you run the tool. The source code is the authority for every entry.

---

## 1. OVERVIEW

### Purpose

Gives the exact flag surface, environment variables, interactive prompts, default folders and exit codes that the source implements. Also marks the risk class of each command group under [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md).

### When to Use

- You need the exact spelling or meaning of a flag.
- You need to check an environment variable before a run.
- You need the prompt order or an exit code for a check.
- You need the risk class of an operation.

### Boundaries

- **In scope**: flags, environment variables, prompts, default folders, output lines and exit codes from `cli/bin/main.cpp` and `cli/bin/operation.cpp`.
- **Out of scope**: install steps and sign-in guidance belong in [install-and-auth.md](./install-and-auth.md). End-to-end tasks belong in [export-workflows.md](./export-workflows.md).

### Key Sources

- `cli/bin/main.cpp` in the Proton repository: flags, environment variables, prompts, default folders, output lines and exit codes.
- `cli/bin/operation.cpp` in the Proton repository: the accepted operation strings.
- [Proton Mail Export support page](https://proton.me/support/proton-mail-export-tool): product facts, EML plus JSON metadata and no pause or resume.

---

## 2. INVOCATION AND OPERATIONS

The binary name in the help output is `proton-mail-export-cli`. The source accepts options only and documents no positional arguments.

| Operation | Command | Risk class | Notes |
|---|---|---|---|
| Backup | `proton-mail-export-cli -o backup` | Change | Creates a local folder and writes unencrypted EML files with JSON metadata. |
| Restore | `proton-mail-export-cli -o restore` | Change | Adds messages to the live mailbox. Needs a yes before it runs. Takes only backups that this tool made. |

The source exposes no command that deletes mail or files for good. No Destroy operation exists.

The non-interactive operation check accepts only exact lowercase `backup` or `restore`. The interactive prompt is case-insensitive and accepts `b`, `backup`, `r` or `restore`.

---

## 3. OPTIONS

| Flag | Value | Risk class | Meaning from the source |
|---|---|---|---|
| `-o, --operation <value>` | `backup` or `restore` | Change | Operation to perform. Help also names `ET_OPERATION`. |
| `-d, --dir <value>` | Directory path | Change | Backup or restore directory. Help also names `ET_DIR`. The source uses `ET_DIR` only for restore. |
| `-u, --user <value>` | Account email | Read | User's account or email. Help also names `ET_USER_EMAIL`. Example input is `alex@example.com`. |
| `-p, --password <value>` | Secret | Access | User's password. Never use. Shell history and the process list keep the secret. The operator types it at the prompt. |
| `-m, --mbox-password <value>` | Secret | Access | Mailbox password for two password mode. Never use. The operator types it at the prompt. |
| `-t, --totp <value>` | Secret | Access | TOTP 2FA code. Never use. The operator types it at the prompt. |
| `-k, --telemetry` | None | Read | Disable anonymous telemetry statistics. Help also names `ET_TELEMETRY_OFF`. |
| `-h, --help` | None | Read | Show help and exit with `0`. |

The source help row for `-u, --user` misses a closing parenthesis. The option itself works.

The source gives no default value for any option. A missing option falls back to its environment variable, then to a prompt.

---

## 4. ENVIRONMENT VARIABLES

| Variable | Risk class | Effect from the source |
|---|---|---|
| `ET_OPERATION` | Change | Operation to perform. Same exact values as `-o`. Only lowercase `backup` or `restore` works. |
| `ET_DIR` | Change | Restore directory only. The backup code ignores `ET_DIR` even though the help text names it for backup too. Use `-d` for backup. |
| `ET_USER_EMAIL` | Read | Account or email. Example value is `alex@example.com`. |
| `ET_USER_PASSWORD` | Access | User's password. Never set. The operator types it at the prompt. |
| `ET_USER_MAILBOX_PASSWORD` | Access | Mailbox password. Never set. The operator types it at the prompt. |
| `ET_TOTP_CODE` | Access | TOTP 2FA code. Never set. The operator types it at the prompt. |
| `ET_TELEMETRY_OFF` | Read | Disables anonymous telemetry when the variable is present. |

A command line option wins over an environment variable when the option value is not empty. A non-empty environment variable wins over a prompt. The source reads `ET_TELEMETRY_OFF` by presence alone. The source reads `ET_OPERATION` by non-empty value.

---

## 5. INTERACTIVE PROMPTS

The tool reads inputs in this order during a run. Empty values, invalid choices and login errors allow three attempts in the source.

| Prompt | When it appears | Accepted input |
|---|---|---|
| `Username` | Login, when no `-u` or `ET_USER_EMAIL` value exists | Non-empty text |
| `Password` | Login, when no password value exists | Secret, echo off |
| `Enter the code from your authenticator app` | 2FA login, when no TOTP value exists | Secret |
| `Mailbox Password` | Two password login, when no mailbox password value exists | Secret, echo off |
| Human verification URL and `Press ENTER to continue` | Login challenge | The operator completes the challenge in a browser and presses ENTER |
| `Operation ((B)ackup/(R)estore))` | After login, when no operation value exists | `b`, `backup`, `r` or `restore`, case-insensitive |
| Default backup path message and `Do you wish to proceed?` | Backup, when no `-d` value exists | `y`, `yes`, `n` or `no`, case-insensitive |
| `Export Path` | Backup, when the operator answers No to the default path | A folder path |
| Disk space warning and `Do you wish to proceed?` | Backup, when expected size is larger than free space | `y`, `yes`, `n` or `no`, case-insensitive |
| `Please specify the path of the backup folder. E.g.: ~/Documents` and `Backup Path` | Restore, when no `-d` or `ET_DIR` value exists | An existing directory |

The default backup prompt shows `<output folder>/<account email>` as the default path. The source then assigns `<output folder>` itself when the operator answers Yes. Use `-d` when the exact folder matters.

For backup, a relative path from `-d` or `Export Path` resolves against the output folder. For restore, only a path typed at `Backup Path` does. A relative `-d` or `ET_DIR` for restore is used as given, so it resolves against the current folder. Use a full path for restore.

For a path prompt, `Path is not a directory` appears when the value points at a file. At the restore prompt, `The specified path does not exist` and `The specified path is not a directory` appear before the prompt asks again. A restore path from `-d` or `ET_DIR` skips these two checks.

---

## 6. DEFAULT FOLDERS AND LOGS

| Item | macOS | Other systems |
|---|---|---|
| Output folder | `~/Downloads/proton-mail-export-cli` | The folder that holds the executable. The source intends the working directory as its fallback. |
| Log folder | `~/Downloads/proton-mail-export-cli/logs` | `<output folder>/logs` |

The source prints `Session Log: <path>` after the version check. The source example folder is `~/Documents` on macOS and Linux and `%USERPROFILE%\Documents` on Windows.

---

## 7. OUTPUT AND TELEMETRY

A backup prints `Starting Export - Path=<path>` then `Export Finished` on success. A restore prints `Starting Restore - Path=<path>` then `Restore Finished` and these four lines.

- `Importable emails: <count>`
- `Successful imports: <count>`
- `Failed imports: <count>`
- `Skipped imports: <count>`

The tool checks for a new version before login. It prints `The export tool is up to date` or a message that names the support page.

Anonymous telemetry is on by default. The process start record notes whether options or environment variables were present. It does not send their values. Disable it with `-k` or `ET_TELEMETRY_OFF`.

---

## 8. EXIT CODES

| Exit code | Meaning in the source |
|---|---|
| `0` | Success. Also `-h` or `--help`, an operator No at a backup prompt or the handled Ctrl+C cancellation path. |
| `1` | Failure. Login failed after three attempts. Input failed after three tries. Operation is unknown. A path or disk error occurred. Backup or restore failed. An unexpected error occurred. |
| `exit(-1)` | The source calls `exit(-1)` from its unrecoverable error callback. The operating system maps that value to its own exit status. |

A backup that stops on the disk space prompt with No returns `0` without writing a backup. A restore with failed imports can still return `0` and show a non-zero `Failed imports` count.
