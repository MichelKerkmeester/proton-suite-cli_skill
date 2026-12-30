---
title: "Upload and Download"
description: "Uploads local files and folders to Drive and downloads them back with explicit conflict strategies."
trigger_phrases:
  - "Upload and Download"
  - "proton-drive filesystem upload"
  - "proton-drive filesystem download"
  - "proton drive conflict strategy"
version: 1.0.0.0
---

# Upload and Download (proton-drive filesystem upload / download)

## 1. OVERVIEW

Uploads local files and folders to Drive and downloads them back with explicit conflict strategies.

The operator uses this surface to copy local data into Drive and bring Drive data back to local disk. Both commands prompt for conflict resolution unless a strategy option is set.

---

## 2. HOW IT WORKS

### What the user gets

`proton-drive filesystem upload [-f STRATEGY] [-d STRATEGY] [-t] localPath... parentPath` uploads files and folders to a remote parent. Files with the same content are automatically skipped. `-f` or `--file-conflict-strategy` accepts `create-new-revision`, `rename`, `replace` and `skip`. `-d` or `--folder-conflict-strategy` accepts `merge`, `rename`, `replace` and `skip`. `replace` trashes the remote file or folder and uploads the local copy. It moves the remote item to trash and does not permanently delete it. `-t` or `--skip-thumbnails` skips thumbnail generation and defaults to false.

`proton-drive filesystem download [-f STRATEGY] [-d STRATEGY] path... localFolder` downloads files and folders. `-f` accepts `rename`, `remove` and `skip`. `-d` accepts `merge`, `rename`, `remove` and `skip`. `remove` deletes the local file or folder and downloads the remote copy. Treat `remove` as a Destroy choice on the exact local target. Proton Docs and Sheets are skipped on download.

The safe scripted pattern is `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` and `proton-drive filesystem download -f rename -d merge /my-files/Work ./restore`. Check an upload with `proton-drive filesystem list --json /my-files/Work` and a download with a directory listing of the local target.

### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `filesystem upload` | Change | `proton-drive filesystem upload [-f STRATEGY] [-d STRATEGY] [-t] localPath... parentPath` |
| `filesystem download` | Change | `proton-drive filesystem download [-f STRATEGY] [-d STRATEGY] path... localFolder` |

### Approval point

Both commands are Change. Show the local source and remote parent for upload, or the remote source and local target for download. Show the chosen strategies and wait for a yes on the exact command and target. When a strategy would be `replace` on upload, explain that the remote item goes to trash. When a strategy would be `remove` on download, explain that local data is deleted and treat it as a Destroy choice on that exact local path.

### Known gaps

Both commands prompt for conflict resolution unless `-f` and `-d` are set, so scripts can stop at a question. `--preserve=timestamps` is documented in the repository README for `filesystem download` but the 0.9.0 help does not list it, so confirm with the installed build's `--help` before relying on it. Proton Docs and Sheets are skipped on download.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/command-reference.md` | Shared | Upload and download syntax, strategy values and risk classes |
| `cli-proton-drive/references/drive-workflows.md` | Shared | Safe upload and download workflows with approval points and checks |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Conflict prompt, local data loss, remote trash and flag differences |
| `cli-proton-drive/ROUTER.md` | Handler | Selects workflow, command and troubleshooting references |
| `shared/references/safety-and-privacy.md` | Shared | Change, Destroy and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/intent-routing/upload-conflict-prompt.md` | Manual playbook | Routes a conflict prompt fault and checks the proposed command and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Filesystem
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `filesystem/upload-and-download.md`

Related references:
- [browse-and-organize.md](browse-and-organize.md) - listing, folder and rename commands
- [trash-and-permanent-deletion.md](trash-and-permanent-deletion.md) - trash, restore and permanent deletion
