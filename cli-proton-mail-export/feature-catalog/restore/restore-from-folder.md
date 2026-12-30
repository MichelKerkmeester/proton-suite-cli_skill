---
title: "Restore from a named folder"
description: "Add a backup made by proton-mail-export-cli back into the live Proton mailbox from a named folder."
trigger_phrases:
  - "restore from a named folder"
  - "restore proton mail backup"
  - "proton-mail-export-cli -o restore -d"
version: 1.0.1.0
---

# Restore from a named folder (proton-mail-export-cli -o restore -d)

## 1. OVERVIEW

Add a backup made by `proton-mail-export-cli` back into the live Proton mailbox from a named folder.

Restore adds messages to the live mailbox and can duplicate messages already there. Restore takes only backups that `proton-mail-export-cli` made.

---

## 2. HOW IT WORKS

### Command and approval

Run `proton-mail-export-cli -o restore -d "/path/to/WorkBackup"`. The command is Change class. Before the run, show the exact command, the backup folder and the target account. State that restore adds messages to the live mailbox and can duplicate messages already there. Wait for a yes on that target.

Give a full path. A relative `-d` for restore resolves against the current folder, not against the output folder that backup uses. A path from `-d` or `ET_DIR` skips the two prompt-time path checks. The operator types every sign-in secret at the prompts.

### Output and result check

Exit code `0` and the lines `Starting Restore - Path=<path>` and `Restore Finished` mark a finished run. Read and report these counts:

- `Importable emails`
- `Successful imports`
- `Failed imports`
- `Skipped imports`

A non-zero `Failed imports` count needs an explanation even when the exit code is `0`. Confirm with the operator that the restored messages appear in the live mailbox.

### Known gaps

Restore adds messages and can duplicate messages. A backup made by another tool is rejected. A path typed at the `Backup Path` prompt resolves relative paths against the output folder, while a relative `-d` resolves against the current folder. `Failed to access backup directory` appears when the restore path is unreadable or invalid. `Failed to create export task` appears when the restore task cannot start.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Restore
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `restore/restore-from-folder.md`

Related references:
- [restore-backup-path-prompt.md](restore-backup-path-prompt.md) - restore with the `Backup Path` prompt
- [directory-selection.md](../options/directory-selection.md) - `-d` and `ET_DIR` path rules
- [exit-codes-and-errors.md](../results/exit-codes-and-errors.md) - exit codes and error messages
