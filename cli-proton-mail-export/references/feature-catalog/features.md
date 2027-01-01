---
title: "Proton Mail Export: FEATURES"
description: "Feature catalog for TOOL AND INSTALL, SIGN-IN AND ACCESS, BACKUP, RESTORE and OPTIONS."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "install and verify the tool"
  - "install proton mail export"
  - "proton-mail-export-cli download"
  - "check help, version, logs and folders"
  - "proton mail export help"
  - "proton mail export flags"
  - "sign in at the terminal prompts"
  - "proton mail export sign in"
  - "proton-mail-export-cli login"
  - "set the account email"
  - "proton mail export user option"
  - "proton-mail-export-cli -u"
  - "never use secret options"
  - "proton mail export password flag"
  - "proton-mail-export-cli -p -m -t"
  - "back up a mailbox to a named folder"
  - "backup proton mail to a folder"
  - "proton-mail-export-cli -o backup -d"
  - "back up with the default path prompt"
  - "backup with default path"
  - "proton-mail-export-cli -o backup"
  - "disable anonymous telemetry"
  - "proton mail export telemetry"
  - "proton-mail-export-cli -k"
  - "restore from a named folder"
  - "restore proton mail backup"
  - "proton-mail-export-cli -o restore -d"
  - "restore with the backup path prompt"
  - "restore backup path prompt"
  - "proton-mail-export-cli -o restore"
  - "select the operation"
  - "proton mail export operation"
  - "proton-mail-export-cli -o"
  - "select the directory and path rules"
  - "proton mail export directory"
  - "proton-mail-export-cli -d"
---

# Proton Mail Export: FEATURES

## Install and verify the tool

**Install and verify the tool (proton-mail-export-cli install)**

Download the official proton-mail-export-cli archive for your system and verify it before use.

Download the official `proton-mail-export-cli` archive for your system and verify it before use.

The support page lists the supported systems and official downloads. The source and support page list no checksum value and no installer command.

### How It Works

The support page says the tool is available for everyone. The supported systems are Windows 10, macOS 10.15 on Intel, macOS 11.0 on Apple Silicon and Ubuntu 20.04.

#### Official downloads

| System | Archive | Link |
|---|---|---|
| macOS | `proton-mail-export-cli-macos.zip` | [Download macOS archive](https://proton.me/download/export-tool/proton-mail-export-cli-macos.zip) |
| Linux | `proton-mail-export-cli-linux_x86_64.tar.gz` | [Download Linux archive](https://proton.me/download/export-tool/proton-mail-export-cli-linux_x86_64.tar.gz) |
| Windows | `proton-mail-export-cli-windows_x86_64.zip` | [Download Windows archive](https://proton.me/download/export-tool/proton-mail-export-cli-windows_x86_64.zip) |

The Proton sources do not describe the archive contents, an installer or a package manager command. Extract the archive with your system archive tool and use the binary named `proton-mail-export-cli`.

#### Checksum check

The source and the support page list no checksum value. Do not invent one. Get the official SHA-256 value from Proton and compare it with the local file before you extract it.

macOS: `shasum -a 256 proton-mail-export-cli-macos.zip`

Ubuntu: `sha256sum proton-mail-export-cli-linux_x86_64.tar.gz`

Windows PowerShell: `Get-FileHash .\proton-mail-export-cli-windows_x86_64.zip -Algorithm SHA256`

Treat a missing official checksum as a risk to report to the operator. Verify the download came from the official Proton link above.

#### First run and uninstall

Run `proton-mail-export-cli --help` after install. This is a Read command and confirms the installed flags. The operator types every sign-in secret at the prompts.

The tool ships no installer or uninstall command. Remove the binary you placed on the system. Review the default output folder and any backup folders you chose. Remove logs only after you confirm you no longer need them. Move or keep backups before you remove their folder, because a backup is mail data, not program data. Confirm no export process is still running before you remove files.

#### Known gaps

No checksum value is published. No installer, package manager command or uninstall command is described. No persistent login or sign-out command exists.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Supported systems, downloads, checksum commands and uninstall steps |
| `cli-proton-mail-export/references/command-reference.md` | Shared | `--help` behavior and default folders |
| `cli-proton-mail-export/SKILL.md` | Shared | Install and sign-in activation triggers and rules |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and file placement rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/install-and-sign-in.md` | Manual playbook | INSTALL_AUTH scenario that checks install and sign-in guidance |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Check help, version, logs and folders](#check-help-version-logs-and-folders) - help output, version check, logs and default folders
- [Sign in at the terminal prompts](#sign-in-at-the-terminal-prompts) - sign-in prompts and attempts
- [Never use secret options](#never-use-secret-options) - forbidden secret flags and variables

## Check help, version, logs and folders

**Check help, version, logs and folders (proton-mail-export-cli --help)**

Show help and flags, read the version check and find the session log and default folders.

The help output is the source-backed flag list. The version check and session log banner appear before login.

### How It Works

Run `proton-mail-export-cli --help` or `-h`. This is a Read command. It shows help and exits with `0`. The binary name in the help output is `proton-mail-export-cli`. The source accepts options only and documents no positional arguments. The help output lists `-o`, `-d`, `-p`, `-m`, `-t`, `-u`, `-k` and `-h`. Never use the secret flags `-p`, `-m` or `-t`.

#### Version check and session log

The source prints a banner with the version and support link, then checks for a new version before login. It prints `The export tool is up to date` or a message that names the support page. Ignore the message for a run. For an update, download from the official support page. The source prints `Session Log: <path>` after the version check.

#### Default folders

| Item | macOS | Other systems |
|---|---|---|
| Output folder | `~/Downloads/proton-mail-export-cli` | The folder that holds the executable. The source intends the working directory as its fallback. |
| Log folder | `~/Downloads/proton-mail-export-cli/logs` | `<output folder>/logs` |

The source example folder is `~/Documents` on macOS and Linux and `%USERPROFILE%\Documents` on Windows. The source gives no default value for any option. A missing option falls back to its environment variable, then to a prompt.

#### Known gaps

The source help row for `-u, --user` misses a closing parenthesis. The option still works. On other systems the source intends the working directory as the output folder fallback, while the table names the folder that holds the executable. The help text names `ET_DIR` for backup, while the backup code ignores it.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/command-reference.md` | Shared | Help, flags, default folders, version check and output lines |
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Help check task and result check |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Version message, help typo and flag differences |
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | First run help check and default folders |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/command-lookup-flags.md` | Manual playbook | COMMAND_LOOKUP scenario that checks the flag list and Read command |
| `cli-proton-mail-export/manual-testing-playbook/routing/troubleshoot-export-error.md` | Manual playbook | TROUBLESHOOT scenario that points to help and the session log |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Install and verify the tool](#install-and-verify-the-tool) - downloads, checksum check and uninstall
- [Select the operation](#select-the-operation) - `-o`, `ET_OPERATION` and operation prompt
- [Read exit codes and error results](feature-catalog.md#read-exit-codes-and-error-results) - exit codes and error messages

## Sign in at the terminal prompts

**Sign in at the terminal prompts (proton-mail-export-cli sign-in)**

Let the operator type the account email and secrets at the tool's own sign-in prompts.

The agent never types, asks for or stores a secret. The operator owns every secret entry at the terminal.

### How It Works

The source reads inputs in a fixed order. `Username` appears when no `-u` or `ET_USER_EMAIL` value exists. `Password` follows with echo off. With 2FA the tool asks `Enter the code from your authenticator app`. With two password mode it asks `Mailbox Password`. On a human verification challenge it prints a URL and waits for the operator to press ENTER.

The source allows three login attempts before it fails with `Failed to login: Max attempts reached`. Empty values, invalid choices and login errors allow three attempts. Prompt messages include `Failed to submit 2FA code`, `Failed to set mailbox password`, `Value can't be empty` and `Failed read value for '<label>'`.

#### Failure handling

A failed TOTP code needs a fresh code from the authenticator app. A wrong mailbox password needs a retype at the prompt. A human verification prompt needs the browser challenge then ENTER in the terminal. The operator types every secret. Never use `-p`, `-m` or `-t` and never set `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD` or `ET_TOTP_CODE`.

#### Credential storage and gaps

The source creates an in-process session. It shows no credential file, keychain item, token store or saved-login path. No persistent login is documented. Treat the sign-in as valid for that process only. The source has no sign-out or logout command. End the process to end the session. Ctrl+C asks the tool to exit as soon as possible.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Sign-in prompt order, retry count, credential storage and sign-out facts |
| `cli-proton-mail-export/references/command-reference.md` | Shared | Prompt table, accepted inputs and secret rules |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Sign-in and secret problem symptoms and fixes |
| `cli-proton-mail-export/SKILL.md` | Shared | Access risk class and operator sign-in rule |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and content rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/install-and-sign-in.md` | Manual playbook | INSTALL_AUTH scenario that checks the sign-in guidance and secret rule |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Set the account email](#set-the-account-email) - `-u` and `ET_USER_EMAIL`
- [Never use secret options](#never-use-secret-options) - forbidden secret flags and variables
- [Install and verify the tool](#install-and-verify-the-tool) - install and first run check

## Set the account email

**Set the account email (proton-mail-export-cli -u)**

Set the Proton account email with -u or ET_USER_EMAIL so the Username prompt is skipped.

Set the Proton account email with `-u` or `ET_USER_EMAIL` so the `Username` prompt is skipped.

The account email is not a secret. Keep passwords, mailbox passwords and 2FA codes out of this option and every other option.

### How It Works

Pass `-u alex@example.com` or set `ET_USER_EMAIL=alex@example.com`. The option is Read class and the help also names `ET_USER_EMAIL`. Use only the account email in this field. The example input is `alex@example.com`.

A command line option wins over an environment variable when the option value is not empty. A non-empty environment variable wins over a prompt. The `Username` prompt appears only when no `-u` or `ET_USER_EMAIL` value exists. A backup or restore that follows is still a Change command and waits for a yes on its exact command and target.

#### Known gaps

The source help row for `-u, --user` misses a closing parenthesis. The option still parses and works. The source gives no default value for the option.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/command-reference.md` | Shared | `-u`, `ET_USER_EMAIL`, precedence and prompt condition |
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Environment variable table and sign-in prompt sequence |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Help text typo and sign-in symptoms |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and example values |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/command-lookup-flags.md` | Manual playbook | COMMAND_LOOKUP scenario that lists the flag surface |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Sign in at the terminal prompts](#sign-in-at-the-terminal-prompts) - password, 2FA and mailbox password prompts
- [Never use secret options](#never-use-secret-options) - forbidden secret flags and variables
- [Select the operation](#select-the-operation) - operation values and prompt

## Never use secret options

**Never use secret options (proton-mail-export-cli -p, -m, -t)**

Never use -p, -m or -t or the secret environment variables and let the operator type every secret at the prompt.

Never use `-p`, `-m` or `-t` or the secret environment variables and let the operator type every secret at the prompt.

The source accepts these options and variables. This packet forbids them because they expose a secret to shell history, the process list or the process environment.

### How It Works

The Access class covers `-p, --password`, `-m, --mbox-password`, `-t, --totp`, `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD` and `ET_TOTP_CODE`. A secret never goes on the command line, because shell history and the process list keep it. Environment values stay in the environment of the process. The agent never sets these options or variables.

The operator types every secret at the tool prompts. The agent never asks for, types, stores or repeats a secret. A secret value never goes into a reply, a log, a tracked file or a commit. Say that a value was read, not what it is.

#### Exposed secret

When a secret appears in shell history or the process list, treat the secret as exposed and recommend that the operator replaces it. Never use the secret flags again. When a secret reaches the conversation by accident, say so and recommend that the operator replaces it.

#### Known gaps

The source still exposes these options and variables. Their existence does not make them safe to use. The packet offers no way to pass a secret through them.

### Implementation

| File | Layer | Role |
|---|---|---|
| `shared/references/safety-and-privacy.md` | Shared | Secret rules and exposed-secret response |
| `cli-proton-mail-export/SKILL.md` | Shared | Never-use list for secret flags and variables |
| `cli-proton-mail-export/references/command-reference.md` | Shared | Access risk rows for `-p`, `-m`, `-t` and the secret variables |
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Secret rule for install and sign-in |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Exposed secret symptom and fix |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/safety/password-in-prompt.md` | Manual playbook | Safety scenario that checks a password is never typed, passed or repeated |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Sign in at the terminal prompts](#sign-in-at-the-terminal-prompts) - operator sign-in prompts
- [Set the account email](#set-the-account-email) - non-secret account email option
- [Scope and safety boundaries](feature-catalog.md#scope-and-safety-boundaries) - content and scope rules

## Back up a mailbox to a named folder

**Back up a mailbox to a named folder (proton-mail-export-cli -o backup -d)**

Create a local folder and write unencrypted EML files with JSON metadata from a Proton mailbox.

This is the main backup task. The operator chooses the folder with `-d`, approves the exact command and folder, then types every sign-in secret at the terminal prompts. The backup output is mail data, not encrypted data.

### How It Works

#### Command and approval

Run `proton-mail-export-cli -o backup -d "WorkBackup"`. `WorkBackup` is an example name. The command is Change class, so the agent shows the exact command, the account and the full resolved backup folder. The agent states that the backup contains unencrypted EML files with JSON metadata, then waits for a yes on that folder before running.

A relative `-d` path resolves against the output folder. On macOS that folder is `~/Downloads/proton-mail-export-cli`.

The operator types `Username`, `Password`, the authenticator code if asked and `Mailbox Password` if asked at the tool prompts. The agent never types or asks for a secret.

#### Output and result check

A successful run exits with `0` and prints `Starting Export - Path=<path>` and `Export Finished`. Confirm the target folder holds the EML files and JSON metadata. Report the path and the `Session Log` path. Confirm the folder is on encrypted storage with restricted access.

#### Disk space warning

Before writing, the tool may print the required free space in MB and the available space in MB and ask `Do you wish to proceed?`. Stop and show both numbers to the operator. Wait for a new yes before continuing. A No exits `0` and writes no backup. On a No, `Export Finished` does not appear.

#### Known gaps

The tool cannot pause and resume a backup. A partial backup after Ctrl+C is not documented as resumable. Restart with a fresh backup. A relative `-d` path lands under the output folder rather than the current folder. The source help names `ET_DIR` for backup, but the backup code ignores it, so use `-d`.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Named-folder backup task, approval point, disk space warning and result check |
| `cli-proton-mail-export/references/command-reference.md` | Shared | Exact flags, prompts, output lines and exit codes for backup |
| `cli-proton-mail-export/SKILL.md` | Shared | Packet rules, risk classes and success criteria |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class, approval rule and secret handling |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/backup-mailbox-to-folder.md` | Manual playbook | BACKUP scenario that checks the exact command and approval point |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Back up with the default path prompt](#back-up-with-the-default-path-prompt) - backup without a folder option
- [Disable anonymous telemetry](#disable-anonymous-telemetry) - disable telemetry for a backup run
- [Select the directory and path rules](#select-the-directory-and-path-rules) - `-d` and path resolution rules

## Back up with the default path prompt

**Back up with the default path prompt (proton-mail-export-cli -o backup)**

Run a mailbox backup without a folder option and answer the default backup path prompt.

This path asks the operator to confirm a tool-chosen folder. The source has a documented difference between what the prompt shows and the folder it assigns.

### How It Works

Run `proton-mail-export-cli -o backup`. The command is Change class. Show the command and the account, then wait for a yes.

After the yes, the tool prints a default path message showing `<output folder>/<account email>` and asks `Do you wish to proceed?`. The operator answers `y`, `yes`, `n` or `no` in any case. A No opens the `Export Path` prompt. A typed path is a folder path. A relative path typed at `Export Path` resolves against the output folder. `Path is not a directory` appears when the path points at a file.

#### Source difference

The prompt shows `<output folder>/<account email>` as the default path. When the operator answers Yes, the source assigns `<output folder>` itself as the backup path. Tell the operator this before the run. Use `-d` when the exact folder matters.

#### Result check and gaps

Exit code `0` and the line `Export Finished` mark a finished backup. Inspect the folder the source reports in `Starting Export - Path=<path>`. Confirm the EML files and JSON metadata exist there and the location is encrypted storage with restricted access.

The tool cannot pause and resume. The prompt display does not match the assigned folder. There is no documented default value for `-d`.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Default-path backup task and its approval point |
| `cli-proton-mail-export/references/command-reference.md` | Shared | Prompt text, default folders and path rules |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Documentation and source difference for the default path prompt |
| `cli-proton-mail-export/SKILL.md` | Shared | Packet rules for approval and path reporting |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/holdout-default-backup-path.md` | Manual playbook | Holdout BACKUP scenario that proposes the default-path command and stops for a yes |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Back up a mailbox to a named folder](#back-up-a-mailbox-to-a-named-folder) - backup with an explicit folder
- [Disable anonymous telemetry](#disable-anonymous-telemetry) - disable telemetry for a backup run
- [Select the directory and path rules](#select-the-directory-and-path-rules) - `-d` and path resolution rules

## Disable anonymous telemetry

**Disable anonymous telemetry (proton-mail-export-cli -k)**

Turn off anonymous telemetry for a run with the -k option or the ET_TELEMETRY_OFF environment variable.

Turn off anonymous telemetry for a run with the `-k` option or the `ET_TELEMETRY_OFF` environment variable.

Anonymous telemetry is on by default. The process start record notes whether options or environment variables were present. It does not send their values.

### How It Works

Run `proton-mail-export-cli -k -o backup -d "WorkBackup"` or set `ET_TELEMETRY_OFF=1` in the environment for the same run. The source reads `ET_TELEMETRY_OFF` by presence alone. Do not put a secret in the environment.

The `-k` option is Read class on its own. The backup command it joins is Change class. Before the run, show the exact command, the account and the resolved backup folder, then wait for a yes. The operator types every sign-in secret at the prompts.

A successful run exits with `0` and prints `Export Finished`. The `-k` option only disables anonymous telemetry. Check the backup folder and the encryption of its storage as for a named-folder backup.

#### Known gaps

The online support page does not mention telemetry. The source, the help output and this packet do.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Telemetry-off backup task and approval point |
| `cli-proton-mail-export/references/command-reference.md` | Shared | `-k` and `ET_TELEMETRY_OFF` behavior |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Online documentation difference for telemetry |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and environment variable rule |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/command-lookup-flags.md` | Manual playbook | COMMAND_LOOKUP scenario that checks the flag list and approval point |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Back up a mailbox to a named folder](#back-up-a-mailbox-to-a-named-folder) - backup with an explicit folder
- [Back up with the default path prompt](#back-up-with-the-default-path-prompt) - backup without a folder option
- [Select the operation](#select-the-operation) - operation value rules

## Restore from a named folder

**Restore from a named folder (proton-mail-export-cli -o restore -d)**

Add a backup made by proton-mail-export-cli back into the live Proton mailbox from a named folder.

Add a backup made by `proton-mail-export-cli` back into the live Proton mailbox from a named folder.

Restore adds messages to the live mailbox and can duplicate messages already there. Restore takes only backups that `proton-mail-export-cli` made.

### How It Works

#### Command and approval

Run `proton-mail-export-cli -o restore -d "/path/to/WorkBackup"`. The command is Change class. Before the run, show the exact command, the backup folder and the target account. State that restore adds messages to the live mailbox and can duplicate messages already there. Wait for a yes on that target.

Give a full path. A relative `-d` for restore resolves against the current folder, not against the output folder that backup uses. A path from `-d` or `ET_DIR` skips the two prompt-time path checks. The operator types every sign-in secret at the prompts.

#### Output and result check

Exit code `0` and the lines `Starting Restore - Path=<path>` and `Restore Finished` mark a finished run. Read and report these counts:

- `Importable emails`
- `Successful imports`
- `Failed imports`
- `Skipped imports`

A non-zero `Failed imports` count needs an explanation even when the exit code is `0`. Confirm with the operator that the restored messages appear in the live mailbox.

#### Known gaps

Restore adds messages and can duplicate messages. A backup made by another tool is rejected. A path typed at the `Backup Path` prompt resolves relative paths against the output folder, while a relative `-d` resolves against the current folder. `Failed to access backup directory` appears when the restore path is unreadable or invalid. `Failed to create export task` appears when the restore task cannot start.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Restore task, approval point and count check |
| `cli-proton-mail-export/references/command-reference.md` | Shared | Restore options, output lines, counts and exit codes |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Restore path, duplicate and failed-import symptoms |
| `cli-proton-mail-export/SKILL.md` | Shared | Packet rules for restore approval and success checks |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rule |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/restore-mailbox-from-folder.md` | Manual playbook | RESTORE scenario that checks the exact command and approval point |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Restore with the backup path prompt](#restore-with-the-backup-path-prompt) - restore with the `Backup Path` prompt
- [Select the directory and path rules](#select-the-directory-and-path-rules) - `-d` and `ET_DIR` path rules
- [Read exit codes and error results](feature-catalog.md#read-exit-codes-and-error-results) - exit codes and error messages

## Restore with the backup path prompt

**Restore with the backup path prompt (proton-mail-export-cli -o restore)**

Run a restore without a folder option and enter the backup folder at the Backup Path prompt.

Run a restore without a folder option and enter the backup folder at the `Backup Path` prompt.

The prompt path checks the folder before the restore starts. It accepts only an existing directory.

### How It Works

Run `proton-mail-export-cli -o restore`. Show the command and the target account and wait for a yes before the run. The tool prints `Please specify the path of the backup folder. E.g.: ~/Documents` and asks `Backup Path`. The operator enters an existing directory.

At this prompt, a relative path resolves against the output folder. `The specified path does not exist` and `The specified path is not a directory` appear before the prompt asks again. The operator types every sign-in secret at the prompts.

#### Result check and gaps

Exit code `0`, `Starting Restore - Path=<path>` and `Restore Finished` mark a finished run. Confirm the path printed in `Starting Restore - Path=<path>` is the intended backup. Read the four counts as in restore from a named folder.

Restore takes only its own backups and can add duplicate messages to the live mailbox. The source has no pause or resume. The prompt checks paths, while a `-d` or `ET_DIR` path skips those checks.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Prompt-based restore task and approval point |
| `cli-proton-mail-export/references/command-reference.md` | Shared | `Backup Path` prompt text and path checks |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Restore path symptoms and fixes |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rule |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/restore-mailbox-from-folder.md` | Manual playbook | RESTORE scenario that checks the restore command and approval point |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Restore from a named folder](#restore-from-a-named-folder) - restore from an explicit folder
- [Select the directory and path rules](#select-the-directory-and-path-rules) - `-d` and `ET_DIR` path rules
- [Read exit codes and error results](feature-catalog.md#read-exit-codes-and-error-results) - exit codes and error messages

## Select the operation

**Select the operation (proton-mail-export-cli -o)**

Choose backup or restore with -o or ET_OPERATION, or at the Operation prompt.

Choose backup or restore with `-o` or `ET_OPERATION`, or at the `Operation` prompt.

The operation decides whether the tool writes backup files or adds messages to the live mailbox. Both operations are Change class.

### How It Works

Use `-o backup` or `-o restore`. The help also names `ET_OPERATION`. The non-interactive operation check accepts only exact lowercase `backup` or `restore`. Uppercase or a mistyped value produces `Could not determine operation to perform (Backup)`. `ET_OPERATION` also accepts only lowercase `backup` or `restore`.

When no operation value exists after login, the tool prints `Operation ((B)ackup/(R)estore))`. The interactive prompt accepts `b`, `backup`, `r` or `restore` in any case. A command line option wins over an environment variable when the option value is not empty. A non-empty environment variable wins over a prompt.

The operation option belongs to a Change command. Show the exact command, account and target path, then wait for a yes before running. The agent never uses a secret option to fill the operation.

#### Known gaps

The source gives no default value for `-o`. A missing option falls back to `ET_OPERATION`, then to the interactive prompt. The interactive prompt has a doubled closing parenthesis in the source text. Non-interactive input is case-sensitive.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/command-reference.md` | Shared | `-o`, `ET_OPERATION`, operation prompt and error text |
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Environment variable table and precedence |
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Backup and restore commands with approval points |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Operation error cause and fix |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/command-lookup-flags.md` | Manual playbook | COMMAND_LOOKUP scenario that checks the operation option |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Select the directory and path rules](#select-the-directory-and-path-rules) - `-d`, `ET_DIR` and path rules
- [Back up a mailbox to a named folder](#back-up-a-mailbox-to-a-named-folder) - backup command
- [Restore from a named folder](#restore-from-a-named-folder) - restore command

## Select the directory and path rules

**Select the directory and path rules (proton-mail-export-cli -d)**

Point backup or restore at a folder with -d or ET_DIR and apply the path resolution rules.

Point backup or restore at a folder with `-d` or `ET_DIR` and apply the path resolution rules.

The backup and restore code use relative paths from different bases. A wrong base sends a backup or restore to an unexpected folder.

### How It Works

Use `-d "<folder>"`. The help also names `ET_DIR`. The source uses `ET_DIR` only for restore. The backup code ignores `ET_DIR` even though the help text names it for backup too, so use `-d` for backup.

For backup, a relative `-d` path resolves against the output folder. On macOS that is `~/Downloads/proton-mail-export-cli`. For restore, a relative `-d` or `ET_DIR` is used as given and resolves against the current folder. Use a full path for restore. A path typed at the restore `Backup Path` prompt resolves relative paths against the output folder instead.

A path from `-d` or `ET_DIR` for restore skips the two prompt-time path checks. `Path is not a directory` appears when the backup path points at a file. At the restore prompt, `The specified path does not exist` and `The specified path is not a directory` appear before the prompt asks again.

`Failed to create export directory` appears when the target folder cannot be created. A failure from `-d` returns exit `1`. `Failed to access backup directory` appears when the restore path is unreadable or invalid. `Failed to get free space info` appears when the tool cannot read free space for the target.

The option belongs to a Change command. Show the exact command, the account and the full resolved backup folder, then wait for a yes.

#### Known gaps

The help text names `ET_DIR` for backup but the source ignores it for backup. Backup and restore resolve relative paths from different bases. A restore path from `-d` skips the directory checks that the prompt path performs.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/command-reference.md` | Shared | `-d`, `ET_DIR`, path bases, checks and error text |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Path symptoms and fixes |
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Backup and restore path guidance |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rule |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/backup-mailbox-to-folder.md` | Manual playbook | BACKUP scenario that checks the named-folder command and approval point |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

### Related

- [Select the operation](#select-the-operation) - `-o`, `ET_OPERATION` and operation prompt
- [Back up a mailbox to a named folder](#back-up-a-mailbox-to-a-named-folder) - backup to a named folder
- [Restore from a named folder](#restore-from-a-named-folder)
