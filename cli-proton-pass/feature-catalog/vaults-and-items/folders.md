---
title: "Folders"
description: "List, create, rename, move and delete folders inside a Proton Pass vault."
trigger_phrases:
  - "Folders"
  - "proton pass folder"
  - "pass-cli folder"
  - "folder create"
version: 1.0.0.0
---

# Folders (pass-cli folder)

## 1. OVERVIEW

List, create, rename, move and delete folders inside a Proton Pass vault.

Folders organize items inside one vault. The commands list folders, create one at the vault root or under a parent, rename one, move one to a new parent and delete one. Folder IDs are scoped to one vault and are case-sensitive per docs.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli folder list` is Read. It accepts `--share-id`, `--vault-name`, `--parent-id` to filter by parent and `--output` default `human` with values `human` and `json`. `pass-cli folder create --name <NAME>` is Change and accepts `--share-id`, `--vault-name` and `--parent-id`. The docs say it prints the new folder ID. `pass-cli folder update --folder-id <FOLDER_ID> --name <NAME>` is Change and renames a folder. It accepts `--share-id` and `--vault-name`. `pass-cli folder delete --folder-id <FOLDER_ID>` is Destroy and accepts `--share-id` and `--vault-name`. `pass-cli folder move --folder-id <FOLDER_ID>` is Change and accepts `--parent-folder-id <PARENT_FOLDER_ID>` as the new parent, `--share-id` and `--vault-name`. Omitting the parent moves the folder to the vault root.

### Approval Points

`folder list` is Read and runs when the request asks for it. `folder create`, `folder update` and `folder move` are Change. Show the exact command, folder and target parent, then wait for a yes. `folder delete` is Destroy. Show the folder ID or name, say what is lost and that the docs name no backup, then wait for a yes on that exact folder.

### Edge Cases and Known Gaps

The docs do not say what happens to items inside a deleted folder, so confirm the folder is empty first with `pass-cli item list --vault-name "Work" --filter-state active` or the operator's own check before proposing a delete. Folder IDs are scoped to one vault and are case-sensitive per docs, so run `folder list` against the same vault and use the exact ID. A folder operation fails with a folder not found message when the ID comes from another vault or differs in case. Binary help shows `--share-id` and `--vault-name` as optional in usage while docs require one vault selector.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Folder commands, flags and risk classes |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Folder not found and destination symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Destroy and Change risk classes and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/safety/delete-folder-for-good.md` | Manual playbook | Checks routing and the Destroy approval point for a folder delete |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Vaults And Items
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `vaults-and-items/folders.md`

Related references:
- [vaults.md](vaults.md) covers the vault that holds folders
- [item-creation.md](item-creation.md) covers placing an item in a folder
