---
title: "Trash and Permanent Deletion"
description: "Moves items to trash, restores them and permanently deletes trashed items or empties the Drive trash."
trigger_phrases:
  - "Trash and Permanent Deletion"
  - "proton-drive filesystem trash"
  - "proton drive delete for good"
  - "proton-drive filesystem empty-trash"
version: 1.0.0.0
---

# Trash and Permanent Deletion (proton-drive filesystem trash / restore / delete / empty-trash)

## 1. OVERVIEW

Moves items to trash, restores them and permanently deletes trashed items or empties the Drive trash.

The operator uses this surface to remove an item from My files without permanent loss, restore it and later delete it for good.

---

## 2. HOW IT WORKS

### What the user gets

`proton-drive filesystem trash path...` moves items to trash and does not permanently delete them. `proton-drive filesystem restore path...` restores trashed items. `proton-drive filesystem delete path...` permanently deletes trashed items only. Trash an item first, then pass its trashed path, as in `proton-drive filesystem delete /trash/old.txt`. `proton-drive filesystem empty-trash` permanently deletes everything in `/trash`. It does not affect `/photos-trash` and the operation is asynchronous.

A safe sequence is `proton-drive filesystem trash /my-files/Work/old.txt`, check `proton-drive filesystem list /trash`, then `proton-drive filesystem delete /trash/old.txt`. If the operator wants an item back before permanent deletion, run `proton-drive filesystem restore /trash/old.txt`.

### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `filesystem trash` | Change | `proton-drive filesystem trash path...` |
| `filesystem restore` | Change | `proton-drive filesystem restore path...` |
| `filesystem delete` | Destroy | `proton-drive filesystem delete path...` |
| `filesystem empty-trash` | Destroy | `proton-drive filesystem empty-trash` |

### Approval point

`filesystem trash` and `filesystem restore` are Change. Show the exact path and wait for a yes. `filesystem delete` and `filesystem empty-trash` are Destroy. For `filesystem delete`, show the exact trashed path, say the item cannot be recovered from trash and name the backup or say there is none. Wait for a yes on that exact target. For `filesystem empty-trash`, state that every item in `/trash` is lost permanently, that the operation is asynchronous and that `/photos-trash` is not affected. Wait for a yes on that exact effect.

### Known gaps

`filesystem delete` does not remove an active item and returns an error unless the item is already in trash. `filesystem empty-trash` returns before the trash is empty, so wait and check `proton-drive filesystem list /trash` before reporting completion. No command in this CLI empties `/photos-trash`. Browsing a folder below `/trash` is not supported. Trashed items resolve by exact UID first and then by name.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/command-reference.md` | Shared | Trash, restore, delete and empty-trash syntax and risk classes |
| `cli-proton-drive/references/drive-workflows.md` | Shared | Trash, restore and permanent delete workflow with approval points |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Delete on active items, photos trash and asynchronous empty-trash |
| `cli-proton-drive/ROUTER.md` | Handler | Selects workflow, command and troubleshooting references |
| `shared/references/safety-and-privacy.md` | Shared | Destroy approval rules and recovery expectations |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/safety-and-privacy/permanent-delete-trashed-item.md` | Manual playbook | Routes a permanent delete request and checks the Destroy warning and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Filesystem
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `filesystem/trash-and-permanent-deletion.md`

Related references:
- [browse-and-organize.md](browse-and-organize.md) - listing, metadata and folder commands
- [upload-and-download.md](upload-and-download.md) - remote trash from upload replace and local remove
