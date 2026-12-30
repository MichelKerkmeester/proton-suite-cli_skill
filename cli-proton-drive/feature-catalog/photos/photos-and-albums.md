---
title: "Photos and Albums"
description: "Shows the photo timeline, uploads and downloads photos and creates, updates and fills albums."
trigger_phrases:
  - "Photos and Albums"
  - "proton-drive photo timeline"
  - "proton drive upload photos"
  - "proton-drive album create"
version: 1.0.1.0
---

# Photos and Albums (proton-drive photo / album)

## 1. OVERVIEW

Shows the photo timeline, uploads and downloads photos and creates, updates and fills albums.

The operator uses this surface to browse the photo timeline, move photos to and from local disk and arrange photos in albums.

---

## 2. HOW IT WORKS

### What the user gets

`proton-drive photo timeline [-d]` lists the photo timeline. `-d` or `--load-details` loads photo details and defaults to false. `proton-drive photo upload [-c STRATEGY] localPath...` uploads local photos and folders to My Photos. It flattens folder structure and prompts for conflict resolution unless `-c` is set. `-c` or `--conflict-strategy` accepts `rename` and `skip`. `rename` adds a unique suffix and `skip` skips the duplicate. No delete option exists. `proton-drive photo download [-c STRATEGY] path... localFolder` downloads photos. `-c` accepts `rename`, `remove` and `skip`. `remove` deletes the local file or folder and downloads the remote copy. Treat `remove` as a Destroy choice on the exact local target.

`proton-drive album list` lists albums. `proton-drive album create name` creates an album. `proton-drive album update [-n NAME] [-c UID] albumPath` changes the album name with `--name` or the cover photo UID with `--cover-photo-uid`. `proton-drive album photos [-d] albumPath` lists album photos and `-d` loads details. `proton-drive album add-photo albumPath photoPath...` adds photos. `proton-drive album remove-photo albumPath photoPath...` removes photos from the album. `proton-drive album delete [-f] [-s] albumPath` deletes an album.

### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `photo timeline` | Read | `proton-drive photo timeline [-d]` |
| `photo upload` | Change | `proton-drive photo upload [-c STRATEGY] localPath...` |
| `photo download` | Change | `proton-drive photo download [-c STRATEGY] path... localFolder` |
| `album list` | Read | `proton-drive album list` |
| `album create` | Change | `proton-drive album create name` |
| `album update` | Change | `proton-drive album update [-n NAME] [-c UID] albumPath` |
| `album delete` | Destroy | `proton-drive album delete [-f] [-s] albumPath` |
| `album photos` | Read | `proton-drive album photos [-d] albumPath` |
| `album add-photo` | Change | `proton-drive album add-photo albumPath photoPath...` |
| `album remove-photo` | Change | `proton-drive album remove-photo albumPath photoPath...` |

### Approval point

`photo timeline`, `album list` and `album photos` are Read and run when the request asks for them. `photo upload`, `photo download`, `album create`, `album update`, `album add-photo` and `album remove-photo` are Change. Show the exact command and target and wait for a yes. `album delete` is treated as Destroy because the 0.9.0 help does not say whether it is permanent or what `--force` and `--save` do. Show what is lost, name the backup or say there is none and wait for a yes on the exact album path.

### Known gaps

`photo download --help` warns that choosing `replace` or `skip` keeps only one image, but the allowed values are `rename`, `remove` and `skip` and there is no `replace`. Use `rename` to keep every image. The timeline can hold several images with the same name. `--preserve=timestamps` is documented in the repository README for `photo download` but the 0.9.0 help does not list it. The `album delete` help gives no description of `-f` or `-s` and does not say whether deletion is permanent. The `album remove-photo` help does not say whether it removes only the album entry or also the photo, so confirm the target first.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/command-reference.md` | Shared | Photo and album syntax, options, help gaps and risk classes |
| `cli-proton-drive/references/drive-workflows.md` | Shared | Photo upload and album workflow with approval points |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Photo download warning and help differences |
| `cli-proton-drive/ROUTER.md` | Handler | Selects workflow, command and troubleshooting references |
| `shared/references/safety-and-privacy.md` | Shared | Change and Destroy risk classes |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/intent-routing/photos-and-album.md` | Manual playbook | Routes a photo upload and album task and checks the proposed commands and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Photos
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `photos/photos-and-albums.md`

Related references:
- [../filesystem/upload-and-download.md](../filesystem/upload-and-download.md) - filesystem transfers and conflict strategies
- [../takeout/account-takeout.md](../takeout/account-takeout.md) - photo export in account takeout
