---
title: "Browse and Organize Files and Folders"
description: "Lists Drive items, shows metadata and sizes and creates, renames, copies or moves files and folders."
trigger_phrases:
  - "Browse and Organize Files and Folders"
  - "proton-drive filesystem list"
  - "proton drive create folder"
  - "proton drive move rename copy"
version: 1.0.1.0
---

# Browse and Organize Files and Folders (proton-drive filesystem list / create-folder / rename / copy / move)

## 1. OVERVIEW

Lists Drive items, shows metadata and sizes and creates, renames, copies or moves files and folders.

The operator uses this surface to inspect a Drive path, check the size of a folder and arrange items inside My files, devices and shared folders.

---

## 2. HOW IT WORKS

### What the user gets

`proton-drive filesystem list [-t TYPE] path` lists a Drive path. Use `/` to list the top-level sections. The root folder is `/my-files`. The `-t` or `--type` filter accepts `file`, `folder`, `album` and `photo`. `proton-drive filesystem info path` shows full node metadata including latest revision details. `proton-drive filesystem size path` calculates the size of a folder including all active and trashed descendants. Use `--json` or `-j` for JSON output.

`proton-drive filesystem create-folder parentPath name` creates a folder under `/my-files`, `/devices` or `/shared-with-me`. `proton-drive filesystem rename path newName` renames a node in place and does not move it. `proton-drive filesystem copy [-n NAME] sourcePath... targetParentPath` copies files and folders across My files, devices and shared folders. `-n` or `--name NAME` sets the name of the copied node. `proton-drive filesystem move sourcePath... targetParentPath` moves items within the same user.

Remote paths are always POSIX paths. Node names are used when available and a node UID works when a name cannot be decrypted or conflicts. Escape a `/` in a node name with a backslash, as in `/my-files/folder/foo\/bar`. Top-level sections are `/my-files`, `/devices`, `/shared-by-me`, `/shared-with-me`, `/trash`, `/albums`, `/photos`, `/photos-shared-by-me`, `/photos-shared-with-me` and `/photos-trash`. Trashed items are resolved by an exact UID first and then by name. Browsing a folder below `/trash` is not supported.

### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `filesystem list` | Read | `proton-drive filesystem list [-t TYPE] path` |
| `filesystem info` | Read | `proton-drive filesystem info path` |
| `filesystem size` | Read | `proton-drive filesystem size path` |
| `filesystem create-folder` | Change | `proton-drive filesystem create-folder parentPath name` |
| `filesystem rename` | Change | `proton-drive filesystem rename path newName` |
| `filesystem copy` | Change | `proton-drive filesystem copy [-n NAME] sourcePath... targetParentPath` |
| `filesystem move` | Change | `proton-drive filesystem move sourcePath... targetParentPath` |

### Approval point

`filesystem list`, `filesystem info` and `filesystem size` are Read and run when the request asks for them. `filesystem create-folder`, `filesystem rename`, `filesystem copy` and `filesystem move` are Change. Show the exact command and target then wait for a yes. For a loop over many targets, show the whole list first.

### Known gaps

Browsing a folder below `/trash` returns `Browsing trashed folders is not supported`. One command cannot mix paths from different top-level sections. Mixing `/my-files` with `/devices` or another section gives `Operation across Drive and Photos is not supported`. A name that cannot be decrypted or that conflicts gives `Node not found`, so use the node UID in the path. `filesystem move` works within the same user and `filesystem copy` is the choice for files between different users.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/command-reference.md` | Shared | Syntax, flags and risk classes for list, info, size, create-folder, rename, copy and move |
| `cli-proton-drive/references/drive-workflows.md` | Shared | Task flows that use folders and file paths |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Path, trash browsing, section mixing and node resolution faults |
| `cli-proton-drive/ROUTER.md` | Handler | Selects command reference, workflow and troubleshooting resources |
| `shared/references/safety-and-privacy.md` | Shared | Read and Change risk classes |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/intent-routing/create-work-folder.md` | Manual playbook | Routes a folder creation task and checks the proposed command and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Filesystem
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `filesystem/browse-and-organize.md`

Related references:
- [upload-and-download.md](upload-and-download.md) - transfers into and out of Drive folders
- [trash-and-permanent-deletion.md](trash-and-permanent-deletion.md) - trash, restore and permanent deletion
