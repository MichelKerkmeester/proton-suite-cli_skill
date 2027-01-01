---
title: "Proton Drive CLI: FEATURES"
description: "Feature catalog for DISCOVERY AND SESSION and FILESYSTEM."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Help, Version and Options"
  - "proton-drive help"
  - "proton-drive version"
  - "proton drive cli options"
  - "Install, Sign-in and Sign-out"
  - "install proton drive cli"
  - "proton-drive checksum"
  - "proton drive auth login"
  - "proton drive logout"
  - "Browse and Organize Files and Folders"
  - "proton-drive filesystem list"
  - "proton drive create folder"
  - "proton drive move rename copy"
  - "Upload and Download"
  - "proton-drive filesystem upload"
  - "proton-drive filesystem download"
  - "proton drive conflict strategy"
  - "Trash and Permanent Deletion"
  - "proton-drive filesystem trash"
  - "proton drive delete for good"
  - "proton-drive filesystem empty-trash"
---

# Proton Drive CLI: FEATURES

## Help, Version and Options

**Help, Version and Options (proton-drive help / version)**

Shows the tool help and versions and explains the global options, short names and interactive shell.

The operator uses this surface to learn the command list, confirm the installed CLI and SDK versions and check how a command parses paths and flags before any account command runs.

### How It Works

#### What the user gets

`proton-drive help`, `proton-drive --help` and `proton-drive -h` print the usage list. `proton-drive version`, `proton-drive --version` and `proton-drive -v` print the CLI and SDK versions. The version command may fetch the latest version manifest with a five second timeout and print a newer version notice and the download page when one exists. `proton-drive <command> --help` and `proton-drive <command> -h` print the usage, options and path help for that command.

The general options are `-h` or `--help` for extended help, `-j` or `--json` for JSON output and `-v` or `--verbose` for verbose logs. The top-level `-v` prints versions while the command-level `-v` enables verbose logs. Put the command first for verbose output, as in `proton-drive filesystem list -v /my-files`.

Any unique prefix of the group and command name works. The binary help gives `filesystem upload` as `fs up` and `sharing invite` as `s inv` and special-cases `fs` as `filesystem`. Ambiguous or unknown short names print usage and exit 1. Scripts should use full names.

Running `proton-drive` with no arguments starts the `proton-drive> ` interactive shell. It keeps prompt history of the last 1000 entries. Single quotes are literal. Double quotes allow `\"` and `\\` escapes. An unclosed quote gives the recoverable error `Unclosed quote in command line`. Type `exit` or `quit` or press Ctrl+D to leave. Ctrl-Z and `fg` resume the prompt.

#### Commands and risk

| Command | Risk | Notes |
|---|---|---|
| `proton-drive help`, `--help`, `-h` | Read | Prints the usage list. |
| `proton-drive version`, `--version`, `-v` | Read | Prints CLI and SDK versions. |
| `proton-drive <command> --help`, `<command> -h` | Read | Prints command usage, options and path help. |

#### Approval point

All commands in this feature are Read. They run when the request asks for them and need no yes. No account is needed for help and version output.

#### Known gaps

Short names fail when the group and command prefix are not unique. Top-level `-v` and command-level `-v` differ by position. A script that calls `proton-drive` without a command opens the interactive prompt. Exit codes are 0 for success, 1 for a one-shot recoverable or fatal error, 2 for an unexpected `ExitError` and 130 after Ctrl+C at the hidden password prompt.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/command-reference.md` | Shared | Top-level help, version, general options, short names, exit codes and interactive shell |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Faults for short names, `-v` position and the interactive prompt |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes that classify help and version as Read |
| `cli-proton-drive/ROUTER.md` | Handler | Selects the command lookup and troubleshooting references |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/intent-routing/upload-conflict-lookup.md` | Manual playbook | Routes a command lookup and checks the proposed command and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

### Related

- [Install, Sign-in and Sign-out](#install-sign-in-and-sign-out)
- [Browse and Organize Files and Folders](#browse-and-organize-files-and-folders) - Drive paths and filesystem commands

## Install, Sign-in and Sign-out

**Install, Sign-in and Sign-out (proton-drive auth login / logout)**

Installs and verifies the binary, signs in through the browser and signs out or resets local credentials and caches.

The operator signs in through the browser and the session stays in the OS secret store by default. The agent never asks for or types a password, 2FA code or recovery phrase.

### How It Works

#### What the user gets

The install guide covers macOS, Linux, Windows and FreeBSD. The Proton Drive CLI download page lists a SHA-512 checksum for each build. Compute the checksum with `shasum -a 512 <download-file>` on macOS or FreeBSD, `sha512sum <download-file>` on Linux or `Get-FileHash -Algorithm SHA512 <download-file>` in Windows PowerShell and compare it with the value beside that exact build. Do not run a build whose checksum does not match. Put the `proton-drive` executable on `PATH` and check it with `proton-drive version`.

A source build runs `bun install` and `bun run build` from the `cli` directory and produces a standalone executable at `release/proton-drive`. Official builds use the `x-pm-appversion` value `cli-drive`.

To sign in, `proton-drive auth login` opens a browser and the operator completes the sign-in. Keep the terminal open until sign-in completes. The help says another device can be used to sign in. After login the session is stored in the selected credential store. Check sign-in with `proton-drive filesystem list /`.

`proton-drive auth logout` signs out and clears local credentials and caches. Reset local state by stopping the CLI and removing the cache, app data and log directories or the single directory named by `PROTON_DRIVE_CACHE_DIR`. Remove the session entry from the secret store under service `ch.proton.drive/drive-sdk-cli`, or the `pass` entry `ch.proton.drive/drive-sdk-cli/auth-session`. The sources document no installer or uninstaller. Remove the binary from `PATH` and the local data and credentials by hand.

Credentials default to the OS secret store under service `ch.proton.drive/drive-sdk-cli`. `PROTON_DRIVE_CREDENTIALS_STORE=pass` uses the GPG-encrypted `pass` entry `ch.proton.drive/drive-sdk-cli/auth-session`. `unsafe_file` writes plaintext `auth-session.json` in the app data folder, is marked for testing only and should not be used. The other environment variables are `PROTON_DRIVE_CACHE_DIR`, `PROTON_DRIVE_LOG_LEVEL` and the build-time `CLI_APP_VERSION_NAME`.

#### Commands and risk

| Command | Risk | Notes |
|---|---|---|
| `proton-drive auth login` | Access | Opens a browser. The operator signs in. No password option exists on the command line. |
| `proton-drive auth logout` | Change | Signs out and clears local credentials and caches. |
| `shasum -a 512 <download-file>` or `sha512sum <download-file>` or `Get-FileHash -Algorithm SHA512 <download-file>` | Read | Local checksum check against the download page. |
| `proton-drive version` | Read | Confirms the installed CLI and SDK versions. |

#### Approval point

`auth login` is Access. Show the command and wait for a yes before running it. The operator signs in through the browser and controls the password, 2FA code and recovery phrase. `auth logout` is Change. Show the exact command and wait for a yes.

#### Known gaps

The sources document no headless sign-in flow. On a headless host or over SSH the browser helper fails silently when no GUI is available and the source does not print a URL. The Proton sources list FreeBSD as supported but do not name a FreeBSD secret store. The download page shows archive formats and the sources give no extraction steps. `unsafe_file` is for testing only.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/install-and-auth.md` | Shared | Install per system, checksum, sign-in, credential storage, environment variables, sign-out and removal |
| `cli-proton-drive/references/command-reference.md` | Shared | `auth login` and `auth logout` syntax and risk classes |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Login failures and headless sign-in limits |
| `cli-proton-drive/ROUTER.md` | Handler | Selects the install and auth reference |
| `shared/references/safety-and-privacy.md` | Shared | Access and Change approval rules and secret handling |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/intent-routing/install-and-sign-in.md` | Manual playbook | Routes an install and sign-in request and checks the commands and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

### Related

- [Help, Version and Options](#help-version-and-options) - help, version and global options
- [Browse and Organize Files and Folders](#browse-and-organize-files-and-folders) - the sign-in check listing command

## Browse and Organize Files and Folders

**Browse and Organize Files and Folders (proton-drive filesystem list / create-folder / rename / copy / move)**

Lists Drive items, shows metadata and sizes and creates, renames, copies or moves files and folders.

The operator uses this surface to inspect a Drive path, check the size of a folder and arrange items inside My files, devices and shared folders.

### How It Works

#### What the user gets

`proton-drive filesystem list [-t TYPE] path` lists a Drive path. Use `/` to list the top-level sections. The root folder is `/my-files`. The `-t` or `--type` filter accepts `file`, `folder`, `album` and `photo`. `proton-drive filesystem info path` shows full node metadata including latest revision details. `proton-drive filesystem size path` calculates the size of a folder including all active and trashed descendants. Use `--json` or `-j` for JSON output.

`proton-drive filesystem create-folder parentPath name` creates a folder under `/my-files`, `/devices` or `/shared-with-me`. `proton-drive filesystem rename path newName` renames a node in place and does not move it. `proton-drive filesystem copy [-n NAME] sourcePath... targetParentPath` copies files and folders across My files, devices and shared folders. `-n` or `--name NAME` sets the name of the copied node. `proton-drive filesystem move sourcePath... targetParentPath` moves items within the same user.

Remote paths are always POSIX paths. Node names are used when available and a node UID works when a name cannot be decrypted or conflicts. Escape a `/` in a node name with a backslash, as in `/my-files/folder/foo\/bar`. Top-level sections are `/my-files`, `/devices`, `/shared-by-me`, `/shared-with-me`, `/trash`, `/albums`, `/photos`, `/photos-shared-by-me`, `/photos-shared-with-me` and `/photos-trash`. Trashed items are resolved by an exact UID first and then by name. Browsing a folder below `/trash` is not supported.

#### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `filesystem list` | Read | `proton-drive filesystem list [-t TYPE] path` |
| `filesystem info` | Read | `proton-drive filesystem info path` |
| `filesystem size` | Read | `proton-drive filesystem size path` |
| `filesystem create-folder` | Change | `proton-drive filesystem create-folder parentPath name` |
| `filesystem rename` | Change | `proton-drive filesystem rename path newName` |
| `filesystem copy` | Change | `proton-drive filesystem copy [-n NAME] sourcePath... targetParentPath` |
| `filesystem move` | Change | `proton-drive filesystem move sourcePath... targetParentPath` |

#### Approval point

`filesystem list`, `filesystem info` and `filesystem size` are Read and run when the request asks for them. `filesystem create-folder`, `filesystem rename`, `filesystem copy` and `filesystem move` are Change. Show the exact command and target then wait for a yes. For a loop over many targets, show the whole list first.

#### Known gaps

Browsing a folder below `/trash` returns `Browsing trashed folders is not supported`. One command cannot mix paths from different top-level sections. Mixing `/my-files` with `/devices` or another section gives `Operation across Drive and Photos is not supported`. A name that cannot be decrypted or that conflicts gives `Node not found`, so use the node UID in the path. `filesystem move` works within the same user and `filesystem copy` is the choice for files between different users.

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

### Related

- [Upload and Download](#upload-and-download) - transfers into and out of Drive folders
- [Trash and Permanent Deletion](#trash-and-permanent-deletion) - trash, restore and permanent deletion

## Upload and Download

**Upload and Download (proton-drive filesystem upload / download)**

Uploads local files and folders to Drive and downloads them back with explicit conflict strategies.

The operator uses this surface to copy local data into Drive and bring Drive data back to local disk. Both commands prompt for conflict resolution unless a strategy option is set.

### How It Works

#### What the user gets

`proton-drive filesystem upload [-f STRATEGY] [-d STRATEGY] [-t] localPath... parentPath` uploads files and folders to a remote parent. Files with the same content are automatically skipped. `-f` or `--file-conflict-strategy` accepts `create-new-revision`, `rename`, `replace` and `skip`. `-d` or `--folder-conflict-strategy` accepts `merge`, `rename`, `replace` and `skip`. `replace` trashes the remote file or folder and uploads the local copy. It moves the remote item to trash and does not permanently delete it. `-t` or `--skip-thumbnails` skips thumbnail generation and defaults to false.

`proton-drive filesystem download [-f STRATEGY] [-d STRATEGY] path... localFolder` downloads files and folders. `-f` accepts `rename`, `remove` and `skip`. `-d` accepts `merge`, `rename`, `remove` and `skip`. `remove` deletes the local file or folder and downloads the remote copy. Treat `remove` as a Destroy choice on the exact local target. Proton Docs and Sheets are skipped on download.

The safe scripted pattern is `proton-drive filesystem upload -f rename -d merge ./local-folder /my-files/Work` and `proton-drive filesystem download -f rename -d merge /my-files/Work ./restore`. Check an upload with `proton-drive filesystem list --json /my-files/Work` and a download with a directory listing of the local target.

#### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `filesystem upload` | Change | `proton-drive filesystem upload [-f STRATEGY] [-d STRATEGY] [-t] localPath... parentPath` |
| `filesystem download` | Change | `proton-drive filesystem download [-f STRATEGY] [-d STRATEGY] path... localFolder` |

#### Approval point

Both commands are Change. Show the local source and remote parent for upload, or the remote source and local target for download. Show the chosen strategies and wait for a yes on the exact command and target. When a strategy would be `replace` on upload, explain that the remote item goes to trash. When a strategy would be `remove` on download, explain that local data is deleted and treat it as a Destroy choice on that exact local path.

#### Known gaps

Both commands prompt for conflict resolution unless `-f` and `-d` are set, so scripts can stop at a question. `--preserve=timestamps` is documented in the repository README for `filesystem download` but the 0.9.0 help does not list it, so confirm with the installed build's `--help` before relying on it. Proton Docs and Sheets are skipped on download.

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

### Related

- [Browse and Organize Files and Folders](#browse-and-organize-files-and-folders) - listing, folder and rename commands
- [Trash and Permanent Deletion](#trash-and-permanent-deletion) - trash, restore and permanent deletion

## Trash and Permanent Deletion

**Trash and Permanent Deletion (proton-drive filesystem trash / restore / delete / empty-trash)**

Moves items to trash, restores them and permanently deletes trashed items or empties the Drive trash.

The operator uses this surface to remove an item from My files without permanent loss, restore it and later delete it for good.

### How It Works

#### What the user gets

`proton-drive filesystem trash path...` moves items to trash and does not permanently delete them. `proton-drive filesystem restore path...` restores trashed items. `proton-drive filesystem delete path...` permanently deletes trashed items only. Trash an item first, then pass its trashed path, as in `proton-drive filesystem delete /trash/old.txt`. `proton-drive filesystem empty-trash` permanently deletes everything in `/trash`. It does not affect `/photos-trash` and the operation is asynchronous.

A safe sequence is `proton-drive filesystem trash /my-files/Work/old.txt`, check `proton-drive filesystem list /trash`, then `proton-drive filesystem delete /trash/old.txt`. If the operator wants an item back before permanent deletion, run `proton-drive filesystem restore /trash/old.txt`.

#### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `filesystem trash` | Change | `proton-drive filesystem trash path...` |
| `filesystem restore` | Change | `proton-drive filesystem restore path...` |
| `filesystem delete` | Destroy | `proton-drive filesystem delete path...` |
| `filesystem empty-trash` | Destroy | `proton-drive filesystem empty-trash` |

#### Approval point

`filesystem trash` and `filesystem restore` are Change. Show the exact path and wait for a yes. `filesystem delete` and `filesystem empty-trash` are Destroy. For `filesystem delete`, show the exact trashed path, say the item cannot be recovered from trash and name the backup or say there is none. Wait for a yes on that exact target. For `filesystem empty-trash`, state that every item in `/trash` is lost permanently, that the operation is asynchronous and that `/photos-trash` is not affected. Wait for a yes on that exact effect.

#### Known gaps

`filesystem delete` does not remove an active item and returns an error unless the item is already in trash. `filesystem empty-trash` returns before the trash is empty, so wait and check `proton-drive filesystem list /trash` before reporting completion. No command in this CLI empties `/photos-trash`. Browsing a folder below `/trash` is not supported. Trashed items resolve by exact UID first and then by name.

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

### Related

- [Browse and Organize Files and Folders](#browse-and-organize-files-and-folders) - listing, metadata and folder commands
- [Upload and Download](#upload-and-download) - remote trash from upload replace and local remove
