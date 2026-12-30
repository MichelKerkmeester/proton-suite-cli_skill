---
title: "Select the operation"
description: "Choose backup or restore with -o or ET_OPERATION, or at the Operation prompt."
trigger_phrases:
  - "select the operation"
  - "proton mail export operation"
  - "proton-mail-export-cli -o"
version: 1.0.1.0
---

# Select the operation (proton-mail-export-cli -o)

## 1. OVERVIEW

Choose backup or restore with `-o` or `ET_OPERATION`, or at the `Operation` prompt.

The operation decides whether the tool writes backup files or adds messages to the live mailbox. Both operations are Change class.

---

## 2. HOW IT WORKS

Use `-o backup` or `-o restore`. The help also names `ET_OPERATION`. The non-interactive operation check accepts only exact lowercase `backup` or `restore`. Uppercase or a mistyped value produces `Could not determine operation to perform (Backup)`. `ET_OPERATION` also accepts only lowercase `backup` or `restore`.

When no operation value exists after login, the tool prints `Operation ((B)ackup/(R)estore))`. The interactive prompt accepts `b`, `backup`, `r` or `restore` in any case. A command line option wins over an environment variable when the option value is not empty. A non-empty environment variable wins over a prompt.

The operation option belongs to a Change command. Show the exact command, account and target path, then wait for a yes before running. The agent never uses a secret option to fill the operation.

### Known gaps

The source gives no default value for `-o`. A missing option falls back to `ET_OPERATION`, then to the interactive prompt. The interactive prompt has a doubled closing parenthesis in the source text. Non-interactive input is case-sensitive.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Options
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `options/operation-selection.md`

Related references:
- [directory-selection.md](directory-selection.md) - `-d`, `ET_DIR` and path rules
- [backup-to-named-folder.md](../backup/backup-to-named-folder.md) - backup command
- [restore-from-folder.md](../restore/restore-from-folder.md) - restore command
