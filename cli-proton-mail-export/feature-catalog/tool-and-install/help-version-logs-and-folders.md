---
title: "Check help, version, logs and folders"
description: "Show help and flags, read the version check and find the session log and default folders."
trigger_phrases:
  - "check help, version, logs and folders"
  - "proton mail export help"
  - "proton mail export flags"
version: 1.0.0.0
---

# Check help, version, logs and folders (proton-mail-export-cli --help)

## 1. OVERVIEW

Show help and flags, read the version check and find the session log and default folders.

The help output is the source-backed flag list. The version check and session log banner appear before login.

---

## 2. HOW IT WORKS

Run `proton-mail-export-cli --help` or `-h`. This is a Read command. It shows help and exits with `0`. The binary name in the help output is `proton-mail-export-cli`. The source accepts options only and documents no positional arguments. The help output lists `-o`, `-d`, `-p`, `-m`, `-t`, `-u`, `-k` and `-h`. Never use the secret flags `-p`, `-m` or `-t`.

### Version check and session log

The source prints a banner with the version and support link, then checks for a new version before login. It prints `The export tool is up to date` or a message that names the support page. Ignore the message for a run. For an update, download from the official support page. The source prints `Session Log: <path>` after the version check.

### Default folders

| Item | macOS | Other systems |
|---|---|---|
| Output folder | `~/Downloads/proton-mail-export-cli` | The folder that holds the executable. The source intends the working directory as its fallback. |
| Log folder | `~/Downloads/proton-mail-export-cli/logs` | `<output folder>/logs` |

The source example folder is `~/Documents` on macOS and Linux and `%USERPROFILE%\Documents` on Windows. The source gives no default value for any option. A missing option falls back to its environment variable, then to a prompt.

### Known gaps

The source help row for `-u, --user` misses a closing parenthesis. The option still works. On other systems the source intends the working directory as the output folder fallback, while the table names the folder that holds the executable. The help text names `ET_DIR` for backup, while the backup code ignores it.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Tool and Install
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `tool-and-install/help-version-logs-and-folders.md`

Related references:
- [install-and-verify.md](install-and-verify.md) - downloads, checksum check and uninstall
- [operation-selection.md](../options/operation-selection.md) - `-o`, `ET_OPERATION` and operation prompt
- [exit-codes-and-errors.md](../results/exit-codes-and-errors.md) - exit codes and error messages
