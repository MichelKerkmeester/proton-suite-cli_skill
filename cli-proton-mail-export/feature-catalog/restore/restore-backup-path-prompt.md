---
title: "Restore with the backup path prompt"
description: "Run a restore without a folder option and enter the backup folder at the Backup Path prompt."
trigger_phrases:
  - "restore with the backup path prompt"
  - "restore backup path prompt"
  - "proton-mail-export-cli -o restore"
version: 1.0.1.0
---

# Restore with the backup path prompt (proton-mail-export-cli -o restore)

## 1. OVERVIEW

Run a restore without a folder option and enter the backup folder at the `Backup Path` prompt.

The prompt path checks the folder before the restore starts. It accepts only an existing directory.

---

## 2. HOW IT WORKS

Run `proton-mail-export-cli -o restore`. Show the command and the target account and wait for a yes before the run. The tool prints `Please specify the path of the backup folder. E.g.: ~/Documents` and asks `Backup Path`. The operator enters an existing directory.

At this prompt, a relative path resolves against the output folder. `The specified path does not exist` and `The specified path is not a directory` appear before the prompt asks again. The operator types every sign-in secret at the prompts.

### Result check and gaps

Exit code `0`, `Starting Restore - Path=<path>` and `Restore Finished` mark a finished run. Confirm the path printed in `Starting Restore - Path=<path>` is the intended backup. Read the four counts as in restore from a named folder.

Restore takes only its own backups and can add duplicate messages to the live mailbox. The source has no pause or resume. The prompt checks paths, while a `-d` or `ET_DIR` path skips those checks.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Restore
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `restore/restore-backup-path-prompt.md`

Related references:
- [restore-from-folder.md](restore-from-folder.md) - restore from an explicit folder
- [directory-selection.md](../options/directory-selection.md) - `-d` and `ET_DIR` path rules
- [exit-codes-and-errors.md](../results/exit-codes-and-errors.md) - exit codes and error messages
