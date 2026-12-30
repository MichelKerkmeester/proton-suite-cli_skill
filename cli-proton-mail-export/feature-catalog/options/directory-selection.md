---
title: "Select the directory and path rules"
description: "Point backup or restore at a folder with -d or ET_DIR and apply the path resolution rules."
trigger_phrases:
  - "select the directory and path rules"
  - "proton mail export directory"
  - "proton-mail-export-cli -d"
version: 1.0.1.0
---

# Select the directory and path rules (proton-mail-export-cli -d)

## 1. OVERVIEW

Point backup or restore at a folder with `-d` or `ET_DIR` and apply the path resolution rules.

The backup and restore code use relative paths from different bases. A wrong base sends a backup or restore to an unexpected folder.

---

## 2. HOW IT WORKS

Use `-d "<folder>"`. The help also names `ET_DIR`. The source uses `ET_DIR` only for restore. The backup code ignores `ET_DIR` even though the help text names it for backup too, so use `-d` for backup.

For backup, a relative `-d` path resolves against the output folder. On macOS that is `~/Downloads/proton-mail-export-cli`. For restore, a relative `-d` or `ET_DIR` is used as given and resolves against the current folder. Use a full path for restore. A path typed at the restore `Backup Path` prompt resolves relative paths against the output folder instead.

A path from `-d` or `ET_DIR` for restore skips the two prompt-time path checks. `Path is not a directory` appears when the backup path points at a file. At the restore prompt, `The specified path does not exist` and `The specified path is not a directory` appear before the prompt asks again.

`Failed to create export directory` appears when the target folder cannot be created. A failure from `-d` returns exit `1`. `Failed to access backup directory` appears when the restore path is unreadable or invalid. `Failed to get free space info` appears when the tool cannot read free space for the target.

The option belongs to a Change command. Show the exact command, the account and the full resolved backup folder, then wait for a yes.

### Known gaps

The help text names `ET_DIR` for backup but the source ignores it for backup. Backup and restore resolve relative paths from different bases. A restore path from `-d` skips the directory checks that the prompt path performs.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Options
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `options/directory-selection.md`

Related references:
- [operation-selection.md](operation-selection.md) - `-o`, `ET_OPERATION` and operation prompt
- [backup-to-named-folder.md](../backup/backup-to-named-folder.md) - backup to a named folder
- [restore-from-folder.md](../restore/restore-from-folder.md) - restore from a named folder
