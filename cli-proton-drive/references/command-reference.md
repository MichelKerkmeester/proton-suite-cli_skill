---
title: Proton Drive CLI Command Reference
description: Exact command and flag reference for Proton Drive CLI 0.9.0, with a risk class for every command.
trigger_phrases:
  - "proton drive commands"
  - "proton-drive flags"
  - "filesystem upload options"
  - "sharing set-url syntax"
  - "conflict strategy values"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Drive CLI Command Reference

Open this page when a request needs the exact spelling of a command, flag or conflict strategy.

---

## 1. OVERVIEW

### Purpose

This reference maps every Proton Drive CLI 0.9.0 command to its syntax, flags and risk class.

### When to Use

- Preparing a `proton-drive` command for the operator to approve.
- Checking which conflict strategy values the tool accepts.
- Confirming whether a command only reads or changes data, deletes data for good or grants access.

### Core Principle

The 0.9.0 binary help is the source for syntax and flags. Commands are grouped by their first word. Risk classes follow the shared safety reference.

### Boundaries

- **In scope**: command syntax, options, strategies, global options, short names, paths and exit codes for version 0.9.0.
- **Out of scope**: install and credential storage in [`install-and-auth.md`](./install-and-auth.md), end-to-end tasks in [`drive-workflows.md`](./drive-workflows.md) and fault handling in [`troubleshooting.md`](./troubleshooting.md).

### Key Sources

- `proton-drive --help` 0.9.0: syntax, flags, allowed values and per-command help.
- `cli/src/cli/`: exit codes, short-name resolution, interactive shell, path rules and option parsing.
- `README.md` and `CHANGELOG.md`: install, environment, storage and release history.

---

## 2. RISK CLASSES AND GENERAL OPTIONS

### Risk Classes

| Class | Meaning in this packet |
|---|---|
| Read | Lists, status, metadata, help or version output. Runs when the request asks for it. |
| Change | Creates, uploads, downloads, renames, moves, trashes, restores or edits data. Needs a yes on the exact command and target. |
| Destroy | Deletes for good, empties trash or may remove data without a clear recovery path. Needs a yes on the exact target and a warning of what is lost. |
| Access | Invites, public links, roles or membership changes. Needs a yes that names who gets what and until when. |

Shared secret and privacy rules live in [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md).

### General Options

| Option | Meaning |
|---|---|
| `-h`, `--help` | Show extended help for a command, for example `proton-drive filesystem upload --help`. Also a top-level flag that prints usage. |
| `-j`, `--json` | Output in JSON format. Lists stream as a JSON array. |
| `-v`, `--verbose` | Enable verbose console logs for a command. Top-level `-v` alone prints versions. |

### Top-Level Help and Version

| Command | Risk | Notes |
|---|---|---|
| `help`, `--help`, `-h` | Read | Prints the usage list. |
| `version`, `--version`, `-v` | Read | Prints the CLI and SDK versions. It may fetch the latest version manifest with a five second timeout. It prints a newer version notice and the download page when one exists. |
| `<command> --help` or `<command> -h` | Read | Prints the usage, options and path help for that command. |

The top-level `-v` and the command-level `-v` differ. Put the command first for verbose output, as in `proton-drive filesystem list -v /my-files`.

### Short Names

Any unique prefix of the group and command name works. The binary help gives two examples: `filesystem upload` becomes `fs up` and `sharing invite` becomes `s inv`. The resolver special-cases `fs` as `filesystem`. An exact group prefix and command name match wins. Otherwise a unique command-name prefix wins. Ambiguous or unknown matches print usage and fail with exit code 1. Scripts should use full names.

### Remote Paths

- Posix paths are always used, regardless of the host OS.
- Node names are used when available. A node UID works when a name cannot be decrypted or conflicts with other nodes.
- Escape a `/` in a node name with a backslash, for example `/my-files/folder/foo\/bar`.
- Examples from the help: `/my-files/folder/file.txt`, `/my-files/folder/foo\/bar` and `/shared-with-me/NODE-UID/file.txt`.
- Top-level sections from the path source: `/my-files`, `/devices`, `/shared-by-me`, `/shared-with-me`, `/trash`, `/albums`, `/photos`, `/photos-shared-by-me`, `/photos-shared-with-me` and `/photos-trash`.
- Use `/` with `filesystem list` to list top-level sections. The root folder is `/my-files`.
- Trashed items are resolved by an exact UID first, then by name. Browsing a folder below `/trash` is not supported.
- Several source paths in one command must come from the same top-level section. Mixing sections, also `/my-files` with `/devices`, gives the error `Operation across Drive and Photos is not supported`.

### Exit Codes

| Code | Meaning |
|---|---|
| `0` | Success. |
| `1` | A one-shot command hit a recoverable or fatal error. This covers command not found, invalid arguments, missing authentication, SDK errors, validation errors and a takeout with failed items. |
| `2` | `ExitError` in the one-shot runner. Not expected from a normal command. The exit code after leaving the interactive shell is not documented. |
| `130` | The operator pressed Ctrl+C at the hidden password prompt. |

### Interactive Shell

Run `proton-drive` with no arguments to start the `proton-drive> ` prompt. It keeps prompt history of the last 1000 entries. Single quotes are literal. Double quotes allow `\"` and `\\` escapes. An unclosed quote gives the recoverable error `Unclosed quote in command line`. Type `exit` or `quit`, or press Ctrl+D, to leave. Ctrl-Z and `fg` resume the prompt. Recoverable errors print and the prompt continues.

---

## 3. AUTH COMMANDS

| Command | Risk | Syntax and notes |
|---|---|---|
| `auth login` | Access | `proton-drive auth login` opens a browser for sign-in. The help says another device can be used. Keep the terminal open until sign-in completes. The operator signs in. There is no password option on the command line. |
| `auth logout` | Change | `proton-drive auth logout` signs out and clears local credentials and caches. |

---

## 4. FILESYSTEM COMMANDS

| Command | Risk | Syntax |
|---|---|---|
| `filesystem list` | Read | `proton-drive filesystem list [-t TYPE] path` |
| `filesystem info` | Read | `proton-drive filesystem info path` |
| `filesystem size` | Read | `proton-drive filesystem size path` |
| `filesystem create-folder` | Change | `proton-drive filesystem create-folder parentPath name` |
| `filesystem upload` | Change | `proton-drive filesystem upload [-f STRATEGY] [-d STRATEGY] [-t] localPath... parentPath` |
| `filesystem download` | Change | `proton-drive filesystem download [-f STRATEGY] [-d STRATEGY] path... localFolder` |
| `filesystem rename` | Change | `proton-drive filesystem rename path newName` |
| `filesystem copy` | Change | `proton-drive filesystem copy [-n NAME] sourcePath... targetParentPath` |
| `filesystem move` | Change | `proton-drive filesystem move sourcePath... targetParentPath` |
| `filesystem trash` | Change | `proton-drive filesystem trash path...` |
| `filesystem restore` | Change | `proton-drive filesystem restore path...` |
| `filesystem delete` | Destroy | `proton-drive filesystem delete path...` |
| `filesystem empty-trash` | Destroy | `proton-drive filesystem empty-trash` |

### `filesystem list`

- `-t`, `--type TYPE`: filter by node type. Values: `file`, `folder`, `album`, `photo`.
- Use `/` to list top-level sections. The root folder is `/my-files`.

### `filesystem info`

Shows full node metadata including latest revision details.

### `filesystem size`

Calculates the size of a folder, including all active and trashed descendants.

### `filesystem create-folder`

Creates a folder in `/my-files`, `/devices` or `/shared-with-me`. It takes `parentPath` and `name`.

### `filesystem upload`

Uploads files and folders. It prompts for conflict resolution unless a strategy option is set. Files with the same content are automatically skipped.

| Option | Values and effect |
|---|---|
| `-f`, `--file-conflict-strategy STRATEGY` | `create-new-revision` creates a new revision of the existing file. `rename` adds a unique suffix. `replace` trashes the remote file or folder and uploads the local copy. `skip` skips the conflicting item. |
| `-d`, `--folder-conflict-strategy STRATEGY` | `merge` merges folder contents. `rename` adds a unique suffix. `replace` trashes the remote file or folder and uploads the local copy. `skip` skips the conflicting item. |
| `-t`, `--skip-thumbnails` | Skips thumbnail generation. Default: `false`. |

`replace` moves the remote item to trash. It does not permanently delete it.

### `filesystem download`

Downloads files and folders. It prompts for conflict resolution unless a strategy option is set. Proton Docs or Sheets are skipped.

| Option | Values and effect |
|---|---|
| `-f`, `--file-conflict-strategy STRATEGY` | `rename` adds a unique suffix. `remove` deletes the local file or folder and downloads the remote copy. `skip` skips the conflicting item. |
| `-d`, `--folder-conflict-strategy STRATEGY` | `merge` merges folder contents. `rename` adds a unique suffix. `remove` deletes the local file or folder and downloads the remote copy. `skip` skips the conflicting item. |

`remove` deletes local data. Treat it as a Destroy choice on the exact local target. The 0.9.0 help does not list `--preserve=timestamps`, while the repository README documents it for this command and `photo download`.

### `filesystem rename`

Renames a node in place. It does not move the node to another folder.

### `filesystem copy`

Copies files and folders across My files, devices and shared folders. `-n` or `--name NAME` sets the name of the copied node.

### `filesystem move`

Moves files and folders within the same user. Use `copy` instead to move files between different users.

### `filesystem trash`

Moves items to trash. It does not permanently delete them. Use `filesystem delete` or `filesystem empty-trash` for permanent deletion.

### `filesystem restore`

Restores trashed items.

### `filesystem delete`

Permanently deletes trashed items only. Trash an item first, then pass its trashed path, for example `/trash/old.txt`. This is a Destroy command.

### `filesystem empty-trash`

Permanently deletes all items in `/trash`. It does not affect `/photos-trash`. The operation is asynchronous. This is a Destroy command.

---

## 5. SHARING COMMANDS

| Command | Risk | Syntax |
|---|---|---|
| `sharing status` | Read | `proton-drive sharing status path` |
| `sharing invite` | Access | `proton-drive sharing invite [-u USER...] [-r ROLE] [-m MESSAGE] [-n] path` |
| `sharing leave` | Change | `proton-drive sharing leave path` |
| `sharing remove` | Access | `proton-drive sharing remove [-e EMAIL...] [-a] path` |
| `sharing set-url` | Access | `proton-drive sharing set-url [--role ROLE] [--password PASSWORD] [--expiration EXPIRATION] path` |
| `sharing remove-url` | Access | `proton-drive sharing remove-url path` |

### `sharing status`

Shows members, pending invitations and public link settings for a node. It is a Read command. Treat any link URL or share detail in the output as private and keep it out of tracked files.

### `sharing invite`

Invites users by email. It updates sharing settings if the node is already shared with those users.

| Option | Meaning |
|---|---|
| `-u`, `--user USER...` | Email addresses of users to invite. May be repeated. |
| `-r`, `--role ROLE` | Role for the invited users. Values: `viewer`, `editor`, `admin`, `inherited`. Default: `viewer`. |
| `-m`, `--message MESSAGE` | Message included in the invitation email as clear text. |
| `-n`, `--include-node-name` | Include the node name in the invitation email as clear text. Default: `false`. |

### `sharing leave`

Leaves a node that was previously shared with the operator.

### `sharing remove`

Removes user access or pending invitations by email.

| Option | Meaning |
|---|---|
| `-e`, `--email EMAIL...` | Email addresses of users to remove. May be repeated. |
| `-a`, `--everyone` | Remove access for everyone. Default: `false`. |

### `sharing set-url`

Creates or updates a public link for the node. Anyone with the link gets access, limited by the link role and expiration.

| Option | Meaning |
|---|---|
| `--role ROLE` | Link role. Values: `viewer`, `editor`. Default: `viewer`. The help labels this as the role of users to invite, but the command sets the public link role. |
| `--password PASSWORD` | Custom password for the shared link. Passing it on the command line exposes it to shell history and the process list. Do not put a real password in a script. |
| `--expiration EXPIRATION` | Expiration date in ISO format, for example `2025-06-06`. |

### `sharing remove-url`

Removes the public link. Direct member access is not affected.

---

## 6. INVITATION COMMANDS

| Command | Risk | Syntax and notes |
|---|---|---|
| `invitation list` | Read | `proton-drive invitation list` lists pending invitations from Drive and Photos. |
| `invitation accept` | Access | `proton-drive invitation accept invitationUid` accepts a pending invitation. Get the UID from `invitation list`. |
| `invitation reject` | Change | `proton-drive invitation reject invitationUid` rejects a pending invitation. Get the UID from `invitation list`. |

---

## 7. ALBUM COMMANDS

| Command | Risk | Syntax |
|---|---|---|
| `album list` | Read | `proton-drive album list` |
| `album create` | Change | `proton-drive album create name` |
| `album update` | Change | `proton-drive album update [-n NAME] [-c UID] albumPath` |
| `album delete` | Destroy | `proton-drive album delete [-f] [-s] albumPath` |
| `album photos` | Read | `proton-drive album photos [-d] albumPath` |
| `album add-photo` | Change | `proton-drive album add-photo albumPath photoPath...` |
| `album remove-photo` | Change | `proton-drive album remove-photo albumPath photoPath...` |

### `album update`

| Option | Meaning |
|---|---|
| `-n`, `--name NAME` | New album name. |
| `-c`, `--cover-photo-uid UID` | Cover photo UID. |

### `album delete`

| Option | Meaning |
|---|---|
| `-f`, `--force` | Default: `false`. The help gives no description. |
| `-s`, `--save` | Default: `false`. The help gives no description. |

The 0.9.0 help does not say whether `album delete` is permanent or what `--force` and `--save` do. Treat it as Destroy and ask the operator before running it.

### `album photos`

`-d` or `--load-details` loads photo details. Default: `false`.

### `album remove-photo`

The help does not say whether this removes only the album entry or also the photo. Treat it as a Change command and confirm the target first.

---

## 8. PHOTO COMMANDS

| Command | Risk | Syntax |
|---|---|---|
| `photo timeline` | Read | `proton-drive photo timeline [-d]` |
| `photo upload` | Change | `proton-drive photo upload [-c STRATEGY] localPath...` |
| `photo download` | Change | `proton-drive photo download [-c STRATEGY] path... localFolder` |

### `photo timeline`

`-d` or `--load-details` loads photo details. Default: `false`.

### `photo upload`

Uploads photos from local files and folders to My Photos. Folder structure is flattened. It prompts for conflict resolution unless a strategy option is set.

| Option | Values and effect |
|---|---|
| `-c`, `--conflict-strategy STRATEGY` | Applied to duplicate photos. `rename` adds a unique suffix. `skip` skips the duplicate. No delete option exists. |

### `photo download`

Downloads photos. It prompts for conflict resolution unless a strategy option is set.

| Option | Values and effect |
|---|---|
| `-c`, `--conflict-strategy STRATEGY` | Applied to all photos. `rename` adds a unique suffix. `remove` deletes the local file or folder and downloads the remote copy. `skip` skips the conflicting item. |

The help warns that the photos timeline can hold several images with the same name. It says that choosing replace or skip keeps only one image, but the allowed values are `rename`, `remove` and `skip`, with no `replace`. Use `rename` to keep every image. `remove` deletes local data and is a Destroy choice on the exact local target. The repository README also documents `--preserve=timestamps`, which the 0.9.0 help does not list.

---

## 9. TAKEOUT COMMANDS

| Command | Risk | Syntax |
|---|---|---|
| `takeout run` | Change | `proton-drive takeout run [-i INCLUDE...] localFolder` |

### `takeout run`

Exports an offline copy of the account into `localFolder` with manifests. It never changes anything in the account. Nothing is exported unless at least one section is selected with `--include`. Proton Docs or Sheets are not supported.

| Include value | Meaning |
|---|---|
| `my-files` | Files and folders from My files. |
| `devices` | Files and folders of each of the operator's computers. |
| `photos` | Photo timeline and albums. |
| `revisions` | Include all older file versions. By default only latest versions are exported. Requires `my-files` or `devices`. |

- `-i`, `--include INCLUDE...` may be repeated. At least one section is required.
- Takeout never prompts. The source forces file strategy `rename` and folder strategy `merge` and disables interactive resolution.
- Output layout from the source: `manifest.json` at the root, then `my-files/`, `devices/` and `photos/` as selected. Each folder gets a `manifest.json`. Each exported file gets a sibling `<name>.manifest.json`.
- With `revisions`, a file with more than one version becomes a folder named after the file. It holds `<timestamp>_<revisionId><extension>` files and `manifest.json`.
- Photo timeline files go under `photos/timeline/<year>/<month>/`. Photos without a capture time go under `photos/timeline/undated/`. Albums go under `photos/albums/<album>/`. Album photos already in the timeline are linked from the album manifest instead of copied.
- Local names are sanitized and deduplicated. `NameRegistry` appends ` (2)`, ` (3)` and so on before the extension. `manifest.json` is reserved.
- Files already on disk are recorded as skipped with `This item was already in the folder and was not exported again.`.
- If any item fails, the command still writes the manifests and then exits with a validation error that reports the failed count.

---

## 10. RELATED RESOURCES

- [`install-and-auth.md`](./install-and-auth.md): install, checksum, sign-in, credential storage, sign-out and removal.
- [`drive-workflows.md`](./drive-workflows.md): complete tasks with approval points and checks.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes, fixes and source differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
