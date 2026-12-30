---
title: "Back up with the default path prompt"
description: "Run a mailbox backup without a folder option and answer the default backup path prompt."
trigger_phrases:
  - "back up with the default path prompt"
  - "backup with default path"
  - "proton-mail-export-cli -o backup"
version: 1.0.0.0
---

# Back up with the default path prompt (proton-mail-export-cli -o backup)

## 1. OVERVIEW

Run a mailbox backup without a folder option and answer the default backup path prompt.

This path asks the operator to confirm a tool-chosen folder. The source has a documented difference between what the prompt shows and the folder it assigns.

---

## 2. HOW IT WORKS

Run `proton-mail-export-cli -o backup`. The command is Change class. Show the command and the account, then wait for a yes.

After the yes, the tool prints a default path message showing `<output folder>/<account email>` and asks `Do you wish to proceed?`. The operator answers `y`, `yes`, `n` or `no` in any case. A No opens the `Export Path` prompt. A typed path is a folder path. A relative path typed at `Export Path` resolves against the output folder. `Path is not a directory` appears when the path points at a file.

### Source difference

The prompt shows `<output folder>/<account email>` as the default path. When the operator answers Yes, the source assigns `<output folder>` itself as the backup path. Tell the operator this before the run. Use `-d` when the exact folder matters.

### Result check and gaps

Exit code `0` and the line `Export Finished` mark a finished backup. Inspect the folder the source reports in `Starting Export - Path=<path>`. Confirm the EML files and JSON metadata exist there and the location is encrypted storage with restricted access.

The tool cannot pause and resume. The prompt display does not match the assigned folder. There is no documented default value for `-d`.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Backup
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `backup/backup-default-path-prompt.md`

Related references:
- [backup-to-named-folder.md](backup-to-named-folder.md) - backup with an explicit folder
- [disable-telemetry.md](disable-telemetry.md) - disable telemetry for a backup run
- [directory-selection.md](../options/directory-selection.md) - `-d` and path resolution rules
