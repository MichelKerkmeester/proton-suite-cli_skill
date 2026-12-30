---
title: "Account Takeout"
description: "Exports an offline copy of the account with a manifest and optional revisions."
trigger_phrases:
  - "Account Takeout"
  - "proton drive takeout"
  - "proton-drive takeout run"
  - "proton drive offline backup"
version: 1.0.0.0
---

# Account Takeout (proton-drive takeout run)

## 1. OVERVIEW

Exports an offline copy of the account with a manifest and optional revisions.

The operator uses this surface to write a local copy of selected account sections. Takeout never changes anything in the account.

---

## 2. HOW IT WORKS

### What the user gets

`proton-drive takeout run [-i INCLUDE...] localFolder` exports an offline copy of the account into `localFolder` with manifests. Nothing is exported unless at least one section is selected with `--include` or `-i`. The include values are `my-files` for files and folders from My files, `devices` for files and folders of each of the operator's computers, `photos` for the photo timeline and albums and `revisions` for all older file versions. `revisions` requires `my-files` or `devices`. By default only latest versions are exported.

Takeout never prompts. The source forces the file strategy `rename`, the folder strategy `merge` and disables interactive resolution. The layout has `manifest.json` at the root, then `my-files/`, `devices/` and `photos/` as selected. Each folder gets a `manifest.json` and each exported file gets a sibling `<name>.manifest.json`. With `revisions`, a file with more than one version becomes a folder named after the file. It holds `<timestamp>_<revisionId><extension>` files and `manifest.json`.

Photo timeline files go under `photos/timeline/<year>/<month>/`. Photos without a capture time go under `photos/timeline/undated/`. Albums go under `photos/albums/<album>/`. Album photos already in the timeline are linked from the album manifest instead of copied. Local names are sanitized and deduplicated. `NameRegistry` appends ` (2)`, ` (3)` and so on before the extension and `manifest.json` is reserved. Files already on disk are recorded as skipped with `This item was already in the folder and was not exported again.`

### Commands and risk

| Command | Risk | Syntax |
|---|---|---|
| `takeout run` | Change | `proton-drive takeout run [-i INCLUDE...] localFolder` |

### Approval point

`takeout run` is Change because it writes local files. Show the local folder and the selected sections and wait for a yes on the exact command and target. State that it never changes the account. `revisions` needs `my-files` or `devices`. Takeout never prompts.

Check the result with exit code 0, the JSON manifest on stdout and `~/Documents/drive-takeout/manifest.json`. Read `included`, `sections` and each section `manifest.json`.

### Known gaps

Proton Docs and Sheets are not supported and are skipped. If any item fails, the command still writes the manifests and then exits 1 with a validation error that reports the failed count. Fix the cause and run takeout again. Existing files on disk are skipped and recorded.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/command-reference.md` | Shared | Takeout syntax, include values, layout, manifest rules and exit behavior |
| `cli-proton-drive/references/drive-workflows.md` | Shared | Account takeout workflow with approval point and result check |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Takeout failures, revisions requirement and skipped Docs or Sheets |
| `cli-proton-drive/ROUTER.md` | Handler | Selects workflow and command references |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and local deliverable location |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/holdout/local-account-snapshot.md` | Manual playbook | Holds out an unusual takeout request and checks the proposed command and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Takeout
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `takeout/account-takeout.md`

Related references:
- [../photos/photos-and-albums.md](../photos/photos-and-albums.md) - photo timeline and album commands
- [../filesystem/browse-and-organize.md](../filesystem/browse-and-organize.md) - My files paths and listing commands
