---
title: "Proton Drive CLI: Feature Catalog"
description: "Unified reference combining the complete feature inventory and current-reality reference for the Proton Drive CLI system."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "proton drive cli"
  - "proton-drive feature catalog"
  - "feature catalog"
  - "Sharing and Invitations"
  - "proton-drive sharing invite"
  - "proton drive share link"
  - "proton-drive invitation list"
  - "Photos and Albums"
  - "proton-drive photo timeline"
  - "proton drive upload photos"
  - "proton-drive album create"
  - "Account Takeout"
  - "proton drive takeout"
  - "proton-drive takeout run"
  - "proton drive offline backup"
  - "Packet Boundaries and Unknown Requests"
  - "proton drive out of scope"
  - "proton-drive unknown request"
  - "proton drive not supported"
  - "privacy and data protection"
  - "proton drive privacy"
  - "proton drive ai access"
  - "what can the ai see"
---

# Proton Drive CLI: Feature Catalog

## Overview

The Proton Drive CLI manages files, folders, photos and sharing from the command line and exports an offline copy of the account. The account owner and their AI assistant use it for work with Proton Drive data.

| Category | Features | Details |
|---|---|---|
| [Discovery and session](#discovery-and-session) | 2 | [features.md](features.md) |
| [Filesystem](#filesystem) | 3 | [features.md](features.md) |
| [Sharing](#sharing) | 1 | [features.md](features.md) |
| [Photos](#photos) | 1 | [features.md](features.md) |
| [Takeout](#takeout) | 1 | [features.md](features.md) |
| [Routing](#routing) | 1 | [features.md](features.md) |
| [Privacy](#privacy) | 1 | [features.md](features.md) |

---

## Discovery and session

| Feature | What it does |
|---|---|
| [Help, Version and Options](features.md#help-version-and-options) | Shows the tool help and versions and explains the global options, short names and interactive shell. |
| [Install, Sign-in and Sign-out](features.md#install-sign-in-and-sign-out) | Installs and verifies the binary, signs in through the browser and signs out or resets local credentials and caches. |

---

## Filesystem

| Feature | What it does |
|---|---|
| [Browse and Organize Files and Folders](features.md#browse-and-organize-files-and-folders) | Lists Drive items, shows metadata and sizes and creates, renames, copies or moves files and folders. |
| [Upload and Download](features.md#upload-and-download) | Uploads local files and folders to Drive and downloads them back with explicit conflict strategies. |
| [Trash and Permanent Deletion](features.md#trash-and-permanent-deletion) | Moves items to trash, restores them and permanently deletes trashed items or empties the Drive trash. |

---

## Sharing

| Feature | What it does |
|---|---|
| [Sharing and Invitations](features.md#sharing-and-invitations) | Shows sharing state, invites or removes people, manages public links and handles Drive and Photos invitations. |

---

## Photos

| Feature | What it does |
|---|---|
| [Photos and Albums](features.md#photos-and-albums) | Shows the photo timeline, uploads and downloads photos and creates, updates and fills albums. |

---

## Takeout

| Feature | What it does |
|---|---|
| [Account Takeout](features.md#account-takeout) | Exports an offline copy of the account with a manifest and optional revisions and never changes the account. |

---

## Routing

| Feature | What it does |
|---|---|
| [Packet Boundaries and Unknown Requests](features.md#packet-boundaries-and-unknown-requests) | Declines requests outside Proton Drive and sends requests for another Proton tool to the suite hub. |

---

## Privacy

| Feature | What it does |
|---|---|
| [Privacy and data protection](features.md#privacy-and-data-protection) | Explains what your AI sees and may do with your Drive data and how to restrict that. |

---

## Notes

- The packet covers the official `proton-drive` binary for Proton Drive, Proton Photos and account takeout.
- Every command carries a risk class from `shared/references/safety-and-privacy.md`.
