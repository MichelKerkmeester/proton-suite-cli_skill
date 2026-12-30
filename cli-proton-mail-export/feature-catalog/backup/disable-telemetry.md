---
title: "Disable anonymous telemetry"
description: "Turn off anonymous telemetry for a run with the -k option or the ET_TELEMETRY_OFF environment variable."
trigger_phrases:
  - "disable anonymous telemetry"
  - "proton mail export telemetry"
  - "proton-mail-export-cli -k"
version: 1.0.0.0
---

# Disable anonymous telemetry (proton-mail-export-cli -k)

## 1. OVERVIEW

Turn off anonymous telemetry for a run with the `-k` option or the `ET_TELEMETRY_OFF` environment variable.

Anonymous telemetry is on by default. The process start record notes whether options or environment variables were present. It does not send their values.

---

## 2. HOW IT WORKS

Run `proton-mail-export-cli -k -o backup -d "WorkBackup"` or set `ET_TELEMETRY_OFF=1` in the environment for the same run. The source reads `ET_TELEMETRY_OFF` by presence alone. Do not put a secret in the environment.

The `-k` option is Read class on its own. The backup command it joins is Change class. Before the run, show the exact command, the account and the resolved backup folder, then wait for a yes. The operator types every sign-in secret at the prompts.

A successful run exits with `0` and prints `Export Finished`. The `-k` option only disables anonymous telemetry. Check the backup folder and the encryption of its storage as for a named-folder backup.

### Known gaps

The online support page does not mention telemetry. The source, the help output and this packet do.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Backup
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `backup/disable-telemetry.md`

Related references:
- [backup-to-named-folder.md](backup-to-named-folder.md) - backup with an explicit folder
- [backup-default-path-prompt.md](backup-default-path-prompt.md) - backup without a folder option
- [operation-selection.md](../options/operation-selection.md) - operation value rules
