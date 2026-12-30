---
title: "Proton Drive CLI: Feature Catalog"
description: "Unified reference combining the complete feature inventory and current-reality reference for the Proton Drive CLI system."
trigger_phrases:
  - "proton drive cli"
  - "proton-drive feature catalog"
  - "feature catalog"
version: 1.0.0.0
---

# Proton Drive CLI: Feature Catalog

This document combines the current feature inventory for the `cli-proton-drive` system into a single reference. The root catalog acts as the system-level directory: it summarizes each capability area, describes what the system does today and points to the per-feature files that carry the deeper implementation and validation anchors.

---

## 1. OVERVIEW

Use this catalog as the canonical inventory for the live `cli-proton-drive` feature surface. The numbered sections below group the system by capability area so readers can move from a top-level summary into per-feature reference files without losing implementation or validation context.

The packet covers the official `proton-drive` binary for Proton Drive, Proton Photos and account takeout. Every command carries a risk class from `shared/references/safety-and-privacy.md`. Read commands run when the request asks for them. Change, Destroy and Access commands wait for a yes on the exact command and target.

---

## 2. DISCOVERY AND SESSION

### Help, Version and Options

#### Description

Shows the tool help and versions and explains the global options, short names and interactive shell.

#### Current Reality

`proton-drive help`, `proton-drive version` and per-command `--help` are Read commands. The packet documents the general options, unique short names and the interactive shell. Scripts should use full names. Known gaps: short names fail on ambiguous or unknown prefixes and top-level `-v` prints versions while command-level `-v` enables verbose logs.

#### Source Files

See [`discovery-and-session/help-version-and-options.md`](discovery-and-session/help-version-and-options.md) for full implementation and test file listings.

---

### Install, Sign-in and Sign-out

#### Description

Installs and verifies the binary, signs in through the browser and signs out or resets local credentials and caches.

#### Current Reality

The packet covers download checks, the SHA-512 checksum commands, source builds and `proton-drive auth login` and `proton-drive auth logout`. The session stays in the OS secret store by default. Known gaps: the sources document no headless sign-in flow, no archive extraction steps and no uninstaller command.

#### Source Files

See [`discovery-and-session/install-sign-in-and-sign-out.md`](discovery-and-session/install-sign-in-and-sign-out.md) for full implementation and test file listings.

---

## 3. FILESYSTEM

### Browse and Organize Files and Folders

#### Description

Lists Drive items, shows metadata and sizes and creates, renames, copies or moves files and folders.

#### Current Reality

`filesystem list`, `filesystem info` and `filesystem size` are Read commands. `filesystem create-folder`, `filesystem rename`, `filesystem copy` and `filesystem move` are Change commands. Known gaps: browsing a folder below `/trash` is not supported and one command cannot mix paths from different top-level sections.

#### Source Files

See [`filesystem/browse-and-organize.md`](filesystem/browse-and-organize.md) for full implementation and test file listings.

---

### Upload and Download

#### Description

Uploads local files and folders to Drive and downloads them back with explicit conflict strategies.

#### Current Reality

`filesystem upload` and `filesystem download` are Change commands that prompt for conflict resolution unless a strategy option is set. `replace` on upload trashes the remote item. `remove` on download deletes the local item and is a Destroy choice on that path. Known gaps: the 0.9.0 help does not list `--preserve=timestamps`, and Proton Docs or Sheets are skipped on download.

#### Source Files

See [`filesystem/upload-and-download.md`](filesystem/upload-and-download.md) for full implementation and test file listings.

---

### Trash and Permanent Deletion

#### Description

Moves items to trash, restores them and permanently deletes trashed items or empties the Drive trash.

#### Current Reality

`filesystem trash` and `filesystem restore` are Change commands. `filesystem delete` and `filesystem empty-trash` are Destroy commands. `filesystem delete` takes trashed items only and needs the trashed path. `filesystem empty-trash` is asynchronous and does not affect `/photos-trash`. Known gaps: no command in this CLI empties `/photos-trash`.

#### Source Files

See [`filesystem/trash-and-permanent-deletion.md`](filesystem/trash-and-permanent-deletion.md) for full implementation and test file listings.

---

## 4. SHARING

### Sharing and Invitations

#### Description

Shows sharing state, invites or removes people, manages public links and handles Drive and Photos invitations.

#### Current Reality

`sharing status` and `invitation list` are Read commands. `sharing leave` and `invitation reject` are Change commands. `sharing invite`, `sharing remove`, `sharing set-url`, `sharing remove-url` and `invitation accept` are Access commands. Known gaps: the `sharing set-url --help` role text is misleading and the changelog and help use different names for a public link. A password passed with `--password` is exposed to shell history and the process list.

#### Source Files

See [`sharing/sharing-and-invitations.md`](sharing/sharing-and-invitations.md) for full implementation and test file listings.

---

## 5. PHOTOS

### Photos and Albums

#### Description

Shows the photo timeline, uploads and downloads photos and creates, updates and fills albums.

#### Current Reality

`photo timeline`, `album list` and `album photos` are Read commands. `photo upload`, `photo download`, `album create`, `album update`, `album add-photo` and `album remove-photo` are Change commands. `album delete` is a Destroy command. Known gaps: `album delete` and `album remove-photo` help text does not state their full effect, and `photo download` help mentions a `replace` value that is not allowed.

#### Source Files

See [`photos/photos-and-albums.md`](photos/photos-and-albums.md) for full implementation and test file listings.

---

## 6. TAKEOUT

### Account Takeout

#### Description

Exports an offline copy of the account with a manifest and optional revisions.

#### Current Reality

`proton-drive takeout run` is a Change command because it writes local files. It never changes the account and never prompts. At least one `--include` section is required and `revisions` requires `my-files` or `devices`. Known gaps: Proton Docs or Sheets are not supported and any failed item makes the command exit 1 after the manifests are written.

#### Source Files

See [`takeout/account-takeout.md`](takeout/account-takeout.md) for full implementation and test file listings.

---

## 7. ROUTING

### Packet Boundaries and Unknown Requests

#### Description

Declines requests outside Proton Drive and sends requests for another Proton tool to the suite hub.

#### Current Reality

The packet directs Proton Pass, VPN, Mail Bridge and Mail Export requests to the suite hub. Requests that match no packet intent return `UNKNOWN_FALLBACK` with the router checklist. Known gaps: the CLI does not support Proton Docs or Sheets, community tools that sign in with a password stay out of scope and work that only a Drive app or the website can do needs another route.

#### Source Files

See [`routing/packet-boundaries-and-unknown-requests.md`](routing/packet-boundaries-and-unknown-requests.md) for full implementation and test file listings.

---

## 8. PRIVACY

### Privacy and data protection

#### Description

Explains what Proton can see when you use Proton Drive, what stays on your computer and what the tool reports.

#### Current Reality

A privacy question loads the privacy page of this packet. It tells apart what Proton promises in its policy and what the source code shows.

#### Source Files

See [`privacy/privacy-and-data-protection.md`](privacy/privacy-and-data-protection.md) for the full behaviour and its sources.
