---
title: Proton Drive CLI Workflows
description: Seven end-to-end Proton Drive CLI tasks with exact commands, approval points and result checks.
trigger_phrases:
  - "upload folder to proton drive"
  - "download from proton drive"
  - "share a proton drive folder"
  - "empty proton drive trash"
  - "proton drive takeout"
  - "upload photos to proton drive"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Drive CLI Workflows

Open this page when the operator asks for a complete Drive task rather than a single command.

---

## 1. OVERVIEW

### Purpose

Each workflow starts from a plain request and ends with a check from the tool, with the approval point named in between.

### When to Use

- Uploading or downloading a folder.
- Inviting a person or creating a public link.
- Trashing, restoring or permanently deleting an item.
- Backing up the account with takeout.
- Uploading photos and adding them to an album.

### Core Principle

Read commands run when asked. Every Change, Destroy and Access step waits for a yes on the exact command and target. Scripts always set conflict strategies.

### Boundaries

- **In scope**: real task sequences using the commands in [`command-reference.md`](./command-reference.md).
- **Out of scope**: install in [`install-and-auth.md`](./install-and-auth.md) and fault diagnosis in [`troubleshooting.md`](./troubleshooting.md).

### Key Sources

- `proton-drive --help` 0.9.0: command syntax and strategy values.
- `cli/src/commands/takeout/`: takeout layout, manifest names and failure behavior.
- `README.md`: timestamps, thumbnails and storage notes.

---

## 2. UPLOAD A LOCAL FOLDER

**Goal**: copy `./local-folder` into `/my-files/Work` without losing a remote item.

```bash
proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work
proton-drive filesystem list --json /my-files/Work
```

**Approval point**: Change. Show the local source, the remote parent and the strategies. `replace` would trash the remote item, so the safer choice is `rename` for files and `merge` for folders.

**Check**: exit code 0 and the new item in the JSON listing. Files with the same content are skipped by the tool.

---

## 3. DOWNLOAD A FOLDER SAFELY

**Goal**: download `/my-files/Work` into `./restore` without deleting local files.

```bash
proton-drive filesystem download -f rename -d merge /my-files/Work ./restore
ls -la ./restore
```

**Approval point**: Change. Show the remote source and local target. `-f remove` and `-d remove` delete the local item and are Destroy choices on that path. The README also documents `--preserve=timestamps` for this command, but the 0.9.0 help does not list it.

**Check**: exit code 0 and the files in `./restore`. Proton Docs or Sheets are skipped by the tool.

---

## 4. INVITE A PERSON AND REMOVE ACCESS

**Goal**: give `alex@example.com` viewer access to `/my-files/Work`, confirm it and later remove it.

```bash
proton-drive sharing status /my-files/Work
proton-drive sharing invite -u alex@example.com -r viewer -m "Please review" /my-files/Work
proton-drive sharing status --json /my-files/Work
proton-drive sharing remove -e alex@example.com /my-files/Work
```

**Approval point**: Access for `invite` and `remove`. Show who gets what role. The message is sent as clear text. Adding `-n` also sends the node name as clear text. Confirm before removing access, because `-a` removes everyone.

**Check**: `sharing status` shows the member or pending invitation before removal and no longer shows it after. `sharing remove` can also cancel a pending invitation.

---

## 5. CREATE AND REMOVE A PUBLIC LINK

**Goal**: publish `/my-files/Work` as a read-only link that expires, then revoke it.

```bash
proton-drive sharing set-url --role viewer --expiration 2026-12-31 /my-files/Work
proton-drive sharing status /my-files/Work
proton-drive sharing remove-url /my-files/Work
```

**Approval point**: Access. `sharing set-url` gives anyone with the link access. State the role and expiration and warn when no expiration is set. `--role editor` lets link holders edit. Do not put a real `--password` on the command line because shell history and the process list keep it.

**Check**: `sharing status` shows the link settings before removal. `sharing remove-url` removes the public link and does not affect direct member access.

---

## 6. TRASH, RESTORE AND PERMANENTLY DELETE

**Goal**: move `old.txt` to trash, restore it once, then trash and delete it for good.

```bash
proton-drive filesystem trash /my-files/Work/old.txt
proton-drive filesystem list /trash
proton-drive filesystem restore /trash/old.txt
proton-drive filesystem trash /my-files/Work/old.txt
proton-drive filesystem delete /trash/old.txt
```

**Approval point**: Change for `trash` and `restore`. Destroy for `delete`. `filesystem delete` takes trashed items only. Show the exact trashed path and say the item cannot be recovered from trash.

**Check**: `filesystem list /trash` shows the item after trash and not after delete. If the operator wants to empty all of `/trash`, `proton-drive filesystem empty-trash` is permanent, is asynchronous and does not affect `/photos-trash`. Ask for a yes on that exact effect.

---

## 7. RUN AN ACCOUNT TAKEOUT

**Goal**: export My files with older versions and photos into `~/Documents/drive-takeout`.

```bash
mkdir -p ~/Documents/drive-takeout
proton-drive takeout run -i my-files -i photos -i revisions --json ~/Documents/drive-takeout
```

**Approval point**: Change, because it writes local files. Show the local folder and the sections. It never changes the account. Takeout never prompts. The source forces `rename` for files and `merge` for folders. `revisions` requires `my-files` or `devices`.

**Check**: exit code 0, the JSON manifest on stdout and `~/Documents/drive-takeout/manifest.json`. Read `included`, `sections` and each section `manifest.json`. Any failed item makes the command exit 1 after the manifests are written. Proton Docs or Sheets are skipped. Photos go under `photos/timeline/<year>/<month>/` and `photos/albums/<album>/`.

---

## 8. UPLOAD PHOTOS AND BUILD AN ALBUM

**Goal**: upload `./photos` to My Photos and add one image to a new album.

```bash
proton-drive photo upload -c rename ./photos
proton-drive photo timeline --json
proton-drive album create "Trip"
proton-drive album add-photo /albums/Trip /photos/IMG_0001.jpg
proton-drive album photos -d /albums/Trip
```

**Approval point**: Change. Show the local photo source and the album name. `photo upload` flattens folders. `-c rename` keeps every duplicate. `photo upload` accepts only `rename` and `skip`.

**Check**: `photo timeline` lists the uploaded image. `album list` shows the album and `album photos -d` shows the linked photo. `album remove-photo` removes the entry from the album, but the help does not say whether the photo itself is affected.

---

## 9. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): exact syntax and risks.
- [`install-and-auth.md`](./install-and-auth.md): install and sign-in.
- [`troubleshooting.md`](./troubleshooting.md): faults and source differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared approval and secret rules.
