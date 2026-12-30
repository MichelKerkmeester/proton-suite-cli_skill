---
title: Proton Mail Export Workflows
description: Seven end-to-end Proton Mail Export tasks with exact commands, the approval point and the result check.
trigger_phrases:
  - "proton mail export workflow"
  - "backup proton mail mailbox"
  - "restore proton mail backup"
  - "proton mail export task"
  - "proton mail export step by step"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Export Workflows

Follow one task from the first command to its result check. Every backup or restore waits for a yes on the exact target before it runs.

---

## 1. OVERVIEW

### Purpose

Turns the tool into seven complete tasks with a command, an approval point and a way to check the outcome. Read [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md) and [command-reference.md](./command-reference.md) before you start.

### When to Use

- The operator asks for a mailbox backup.
- The operator asks to restore a backup made by this tool.
- You need a safe sequence for a sign-in with 2FA or two password mode.
- You need to handle the default path prompt or the disk space warning.

### Boundaries

- **In scope**: the command to run, the approval point and the result check for each task.
- **Out of scope**: full flag details belong in [command-reference.md](./command-reference.md). Failure fixes belong in [troubleshooting.md](./troubleshooting.md).

---

## 2. CHECK THE INSTALL AND FLAGS

### Command

```bash
proton-mail-export-cli --help
```

### Approval Point

This is a Read command. Run it when the request asks for help or when you need to confirm the installed flags.

### Result Check

Exit code is `0`. The help output lists `-o`, `-d`, `-p`, `-m`, `-t`, `-u`, `-k` and `-h`. Never use the secret flags `-p`, `-m` or `-t`.

---

## 3. BACK UP A MAILBOX TO A NAMED FOLDER

### Command

```bash
proton-mail-export-cli -o backup -d "WorkBackup"
```

The name `WorkBackup` is an example. A relative `-d` path resolves against the output folder. On macOS that is `~/Downloads/proton-mail-export-cli`.

### Approval Point

Before you run the command, show the operator the exact command, the account and the full resolved backup folder. State that the backup contains unencrypted EML files with JSON metadata. Wait for a yes on that folder. The operator types `Username`, `Password`, the TOTP code if asked and `Mailbox Password` if asked.

### Result Check

Exit code is `0`. Output contains `Starting Export - Path=<path>` and `Export Finished`. Confirm the target folder holds the EML files and JSON metadata. Report the path and the `Session Log` path. Confirm the folder is on encrypted storage with restricted access.

---

## 4. BACK UP WITH THE DEFAULT PATH PROMPT

### Command

```bash
proton-mail-export-cli -o backup
```

### Approval Point

Show the command and account and wait for a yes. The tool then prints a default path and asks `Do you wish to proceed?`. The operator answers `Yes` or `No`. A `No` opens the `Export Path` prompt. The source assigns the base output folder when the operator answers Yes, even though the prompt shows the account email under it. Tell the operator this before the run.

### Result Check

Exit code is `0` and output contains `Export Finished`. Inspect the folder the source reports in `Starting Export - Path=<path>`. Confirm the EML files and JSON metadata exist there and the location is encrypted storage.

---

## 5. BACK UP WITH TELEMETRY DISABLED

### Command

```bash
proton-mail-export-cli -k -o backup -d "WorkBackup"
```

The same run works with `ET_TELEMETRY_OFF=1` in the environment. Do not put a secret in the environment.

### Approval Point

Before the run, show the exact command, account and resolved backup folder and wait for a yes. The operator types every sign-in secret at the prompts.

### Result Check

Exit code is `0` and output contains `Export Finished`. The `-k` option only disables anonymous telemetry. Check the backup folder and the encryption of its storage as in task 3.

---

## 6. RESTORE A BACKUP INTO THE LIVE MAILBOX

### Command

```bash
proton-mail-export-cli -o restore -d "/path/to/WorkBackup"
```

The folder must be a backup made by `proton-mail-export-cli`. Restore takes only its own backups. Give the full path, because a relative `-d` for restore resolves against the current folder and not against the output folder that backup uses.

### Approval Point

Before you run the command, show the operator the exact command, the backup folder and the target account. State that restore adds messages to the live mailbox and can duplicate messages already there. Wait for a yes on that target. The operator types every sign-in secret at the prompts.

### Result Check

Exit code is `0`. Output contains `Starting Restore - Path=<path>` and `Restore Finished`. Read these counts:

- `Importable emails`
- `Successful imports`
- `Failed imports`
- `Skipped imports`

Report all four counts. A non-zero `Failed imports` count needs an explanation even when the exit code is `0`. Confirm with the operator that the restored messages appear in the live mailbox.

---

## 7. RESTORE WITH THE BACKUP PATH PROMPT

### Command

```bash
proton-mail-export-cli -o restore
```

### Approval Point

Show the command and target account and wait for a yes before the run. The tool prints `Please specify the path of the backup folder. E.g.: ~/Documents` and `Backup Path`. The operator enters an existing directory. The operator types every sign-in secret at the prompts.

### Result Check

Exit code is `0` and output contains `Restore Finished` with the four import counts. Confirm the path printed in `Starting Restore - Path=<path>` is the intended backup. Check the counts and the live mailbox as in task 6.

---

## 8. ABORT OR CONTINUE AT THE DISK SPACE WARNING

### Command

```bash
proton-mail-export-cli -o backup -d "WorkBackup"
```

### Approval Point

The tool prints the required free space in MB and the available space in MB, then asks `Do you wish to proceed?`. Stop and show both numbers to the operator. Wait for a new yes before continuing. A `No` exits with `0` and writes no backup.

### Result Check

On `No`, the exit code is `0` and `Export Finished` does not appear. Report that no backup ran. On `Yes`, the run continues as in task 3. Check for `Export Finished` and inspect the target folder.
