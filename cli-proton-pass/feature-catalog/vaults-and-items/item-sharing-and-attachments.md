---
title: "Item sharing and attachments"
description: "Share items, manage item members and list, download or upload item attachments."
trigger_phrases:
  - "Item sharing and attachments"
  - "share item"
  - "pass-cli item share"
  - "proton pass item attachment"
version: 1.0.0.0
---

# Item sharing and attachments (pass-cli item share / item member / item attachment)

## 1. OVERVIEW

Share items, manage item members and list, download or upload item attachments.

An item can be shared with another person or group through the item's own share ID and item ID. Item members can be listed, have their role changed or be removed. Attachments can be listed, downloaded to a local path or uploaded from a local file.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli item share [EMAIL]` is Access. It requires `--share-id <SHARE_ID>` and `--item-id <ITEM_ID>`, and takes a recipient through a positional email, `--group-id` or `--group-name`, plus `--role` default `viewer` with values `viewer`, `editor` and `manager`. The docs say choose one of email, group ID or group name. `pass-cli item member list` is Read and requires `--share-id` and `--item-id`, with `--output` default `human`. `pass-cli item member update` is Access and requires `--share-id`, `--member-share-id` and `--role` with values `viewer`, `editor` and `manager`. `pass-cli item member remove` is Access and requires `--share-id` and `--member-share-id`. `pass-cli item attachment list` is Read. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title` and `--output` and lists attachments with IDs, names and sizes per docs. `pass-cli item attachment download` is Access. It requires `--share-id`, `--item-id`, `--attachment-id` and `--output` and writes attachment content to the output path. `pass-cli item attachment upload` is Change. It requires `--file <FILE>`, and accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title`, `--name` and `--concurrency` default `4`.

### Approval Points

`item share`, `item member update`, `item member remove` and `item attachment download` are Access. Show the item, recipient or member, role and output path, then wait for a yes. `item attachment upload` is Change. Show the file, item and target, then wait for a yes. `item member list` and `item attachment list` are Read and run when the request asks for them.

### Edge Cases and Known Gaps

The docs example for `item attachment download` omits `--output`, while binary help requires it along with `--share-id`, `--item-id` and `--attachment-id`. Attachment content may hold secrets, so do not print a downloaded file into the conversation. The docs say `item share` takes one recipient among email, group ID and group name. For groups, `organization group list` is for organization admins only per binary help. A shared item is listed by `item member list` against the item's share ID and item ID, not by the vault member list.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Item share, member and attachment commands and flags |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Attachment output and recipient symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SHARE_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access and Change risk classes and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/holdout-and-negative/accountant-can-read-item.md` | Manual playbook | Holdout wording for a viewer share on one item |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Vaults And Items
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `vaults-and-items/item-sharing-and-attachments.md`

Related references:
- [vault-sharing-and-invites.md](vault-sharing-and-invites.md) covers vault sharing and invites
- [item-management.md](item-management.md) covers item fields and deletion
