---
title: "Archive export"
description: "Write a Proton Pass vault archive to a file with optional attachments and password encryption."
trigger_phrases:
  - "Archive export"
  - "export proton pass"
  - "pass-cli export archive"
  - "proton pass archive"
version: 1.0.0.0
---

# Archive export (pass-cli export archive)

## 1. OVERVIEW

Write a Proton Pass vault archive to a file with optional attachments and password encryption.

`pass-cli export archive` writes decrypted vault and item data to an HTML file. It can cover chosen vaults or all vaults plus shared items, embed attachments and encrypt the archive with a password. The docs say the file is not protected unless `--encrypt` is used.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli export archive` is Access. `--vault-name <NAME>` is repeatable and omitting it exports all vaults plus shared items per help. `--include-attachments` embeds attachments. `--encrypt` encrypts the archive with a password using AES-256-GCM and Argon2id. `--password-env <PASSWORD_ENV>` names the environment variable that holds the password and requires `--encrypt`. `-o, --output <OUTPUT>` sets the output path and defaults to `proton-pass-archive.html`. The docs say that without `--password-env` the tool prompts for the password twice.

### Approval Points

`export archive` is Access because it writes decrypted vault data to a file. Show the vault or vaults, whether attachments are included, whether encryption is on and the output path. Wait for a yes. Put the file in a folder the operator names, outside this repository. The operator types the password in their own terminal with a command such as `read -rs ARCHIVE_PASSWORD && export ARCHIVE_PASSWORD`, and the agent never reads or repeats it.

### Edge Cases and Known Gaps

The docs warn that the archive still holds sensitive data if it is unencrypted, so confirm the file is stored safely and never print its contents. The default output name `proton-pass-archive.html` is a plain HTML file in the working directory if no output path is given, so name the output explicitly. The agent must never read the password environment variable or put a password on the command line. The docs say opening an encrypted archive in a browser asks for the password before showing content.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | `export archive` flags, defaults and risk class |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 8 export steps and approval point |
| `cli-proton-pass/ROUTER.md` | Shared | `EXPORT_BACKUP` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class, secret handling and file rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/encrypted-archive-export.md` | Manual playbook | Checks routing and the Access approval point for an encrypted export |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Export
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `export/archive-export.md`

Related references:
- [vaults.md](../vaults-and-items/vaults.md) covers the vaults an archive can include
- [item-management.md](../vaults-and-items/item-management.md) covers item data that an archive holds
