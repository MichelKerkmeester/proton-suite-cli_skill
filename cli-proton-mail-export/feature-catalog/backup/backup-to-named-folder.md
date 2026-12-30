---
title: "Back up a mailbox to a named folder"
description: "Create a local folder and write unencrypted EML files with JSON metadata from a Proton mailbox."
trigger_phrases:
  - "back up a mailbox to a named folder"
  - "backup proton mail to a folder"
  - "proton-mail-export-cli -o backup -d"
version: 1.0.0.0
---

# Back up a mailbox to a named folder (proton-mail-export-cli -o backup -d)

## 1. OVERVIEW

Create a local folder and write unencrypted EML files with JSON metadata from a Proton mailbox.

This is the main backup task. The operator chooses the folder with `-d`, approves the exact command and folder, then types every sign-in secret at the terminal prompts. The backup output is mail data, not encrypted data.

---

## 2. HOW IT WORKS

### Command and approval

Run `proton-mail-export-cli -o backup -d "WorkBackup"`. `WorkBackup` is an example name. The command is Change class, so the agent shows the exact command, the account and the full resolved backup folder. The agent states that the backup contains unencrypted EML files with JSON metadata, then waits for a yes on that folder before running.

A relative `-d` path resolves against the output folder. On macOS that folder is `~/Downloads/proton-mail-export-cli`.

The operator types `Username`, `Password`, the authenticator code if asked and `Mailbox Password` if asked at the tool prompts. The agent never types or asks for a secret.

### Output and result check

A successful run exits with `0` and prints `Starting Export - Path=<path>` and `Export Finished`. Confirm the target folder holds the EML files and JSON metadata. Report the path and the `Session Log` path. Confirm the folder is on encrypted storage with restricted access.

### Disk space warning

Before writing, the tool may print the required free space in MB and the available space in MB and ask `Do you wish to proceed?`. Stop and show both numbers to the operator. Wait for a new yes before continuing. A No exits `0` and writes no backup. On a No, `Export Finished` does not appear.

### Known gaps

The tool cannot pause and resume a backup. A partial backup after Ctrl+C is not documented as resumable. Restart with a fresh backup. A relative `-d` path lands under the output folder rather than the current folder. The source help names `ET_DIR` for backup, but the backup code ignores it, so use `-d`.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Backup
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `backup/backup-to-named-folder.md`

Related references:
- [backup-default-path-prompt.md](backup-default-path-prompt.md) - backup without a folder option
- [disable-telemetry.md](disable-telemetry.md) - disable telemetry for a backup run
- [directory-selection.md](../options/directory-selection.md) - `-d` and path resolution rules
