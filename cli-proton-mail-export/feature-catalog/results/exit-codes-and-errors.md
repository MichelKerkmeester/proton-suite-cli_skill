---
title: "Read exit codes and error results"
description: "Read the exit code, output lines and error messages to decide whether a backup or restore finished."
trigger_phrases:
  - "read exit codes and error results"
  - "proton mail export exit code"
  - "proton mail export error"
version: 1.0.0.0
---

# Read exit codes and error results (proton-mail-export-cli exit codes)

## 1. OVERVIEW

Read the exit code, output lines and error messages to decide whether a backup or restore finished.

Exit code `0` does not always mean a backup or restore completed. A non-zero count can hide behind exit `0`.

---

## 2. HOW IT WORKS

### Exit codes

| Exit code | Meaning in the source |
|---|---|
| `0` | Success. Also `-h` or `--help`, an operator No at a backup prompt or the handled Ctrl+C cancellation path. |
| `1` | Failure. Login failed after three attempts. Input failed after three tries. Operation is unknown. A path or disk error occurred. Backup or restore failed. An unexpected error occurred. |
| `exit(-1)` | The source calls `exit(-1)` from its unrecoverable error callback. The operating system maps that value to its own exit status. |

A backup that stops on the disk space prompt with No returns `0` without writing a backup. Check for `Export Finished`. If it is absent then no backup completed. A restore with failed imports can still return `0` and show a non-zero `Failed imports` count.

### Output lines and error text

A backup prints `Starting Export - Path=<path>` then `Export Finished` on success. A restore prints `Starting Restore - Path=<path>` then `Restore Finished` and these four lines: `Importable emails: <count>`, `Successful imports: <count>`, `Failed imports: <count>` and `Skipped imports: <count>`.

Error text includes `Failed to login: Max attempts reached`, `Failed to submit 2FA code`, `Failed to set mailbox password`, `Could not determine operation to perform (Backup)`, `Failed to create export directory`, `Failed to access backup directory`, `Failed to get free space info`, `This operation requires at least <N> MB of free space`, `Received Ctrl+C, exiting as soon as possible`, `Failed to create export task`, `The application ran into an unrecoverable error`, `Encountered unexpected error: <text>` and `Kill switch enabled.`

### Recovery and approval

Exit code `1` with no clear message needs the last message and the `Session Log` path printed by the run. Fix the named cause. On `The application ran into an unrecoverable error`, read the log in the output folder under `logs` and report the failure. Do not retry blindly. On `Kill switch enabled.`, stop and report the message. Do not bypass it. Any retry of a backup or restore is a Change command and waits for a new yes on the exact command and target.

### Known gaps

A No at a prompt exits `0` with no backup. A restore can exit `0` with failed imports. An unrecoverable error uses `exit(-1)`, whose exit status depends on the operating system. Some failures exit `1` without a clear message.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/command-reference.md` | Shared | Exit codes, output lines and counts |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Error messages, causes and fixes |
| `cli-proton-mail-export/references/export-workflows.md` | Shared | Result checks and disk space warning behavior |
| `cli-proton-mail-export/SKILL.md` | Shared | Success criteria for backup and restore output |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/troubleshoot-export-error.md` | Manual playbook | TROUBLESHOOT scenario that checks error guidance and the approval point |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

---

## 4. SOURCE METADATA

- Group: Results
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `results/exit-codes-and-errors.md`

Related references:
- [help-version-logs-and-folders.md](../tool-and-install/help-version-logs-and-folders.md) - session log path and version message
- [restore-from-folder.md](../restore/restore-from-folder.md) - restore counts and result check
- [backup-to-named-folder.md](../backup/backup-to-named-folder.md) - backup output and result check
