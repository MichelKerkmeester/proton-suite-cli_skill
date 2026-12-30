---
title: "Item management"
description: "List, view, update, move, trash, restore, delete and read one-time codes for Proton Pass items and create email aliases."
trigger_phrases:
  - "Item management"
  - "proton pass item"
  - "pass-cli item list"
  - "proton pass totp"
version: 1.0.1.0
---

# Item management (pass-cli item / pass-cli item totp / pass-cli item alias)

## 1. OVERVIEW

List, view, update, move, trash, restore, delete and read one-time codes for Proton Pass items and create email aliases.

Item management covers reading item metadata and secrets, editing fields, moving items between vaults or folders, moving items to and from trash, permanent deletion, one-time codes and email aliases. Reading a secret through `item view`, `item totp` or `item list --show-secrets` is Access.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli item list [VAULT_NAME]` is Read without `--show-secrets` and Access with `--show-secrets`. It accepts `--share-id`, `--vault-name`, `--filter-type` with values `note`, `login`, `alias`, `credit-card`, `identity`, `ssh-key`, `wifi` and `custom`, `--filter-state` with values `active` and `trashed`, `--sort-by` with values `alphabetic-asc`, `alphabetic-desc`, `created-asc` and `created-desc` and `--output` of `human` or `json`. `--show-secrets` includes full content in JSON, requires `--output json` and is not allowed with agent sessions. `pass-cli item view [URI]` is Access. It accepts a URI of the form `pass://SHARE_ID/ITEM_ID[/FIELD]`, plus `--share-id`, `--vault-name`, `--item-id`, `--item-title`, `--field` and `--output`. It prints item fields including secret fields. `pass-cli item update` is Change. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title`, repeatable `--field` in the form `field_name=field_value` and `--field-type` default `text` with values `text`, `hidden` and `totp`. The docs require at least one `--field`. `pass-cli item move` is Change. It accepts `--from-share-id`, `--from-vault-name`, `--item-id`, `--item-title`, `--to-share-id`, `--to-vault-name`, `--to-folder-id` and `--to-share-root`. The docs require exactly one destination and say cross-vault moves return a new item ID. `pass-cli item trash` and `pass-cli item untrash` are Change and move an item to or from trash. `pass-cli item delete --share-id <SHARE_ID> --item-id <ITEM_ID>` is Destroy and permanently deletes the item with no undo per docs. `pass-cli item totp [URI]` is Access. It accepts the same selector flags as `item view` and prints TOTP codes. The docs say it supports `?totp=code` and `?totp=uri` in references. `pass-cli item alias create --prefix <PREFIX>` is Change and creates an email alias. It accepts `--share-id`, `--vault-name` and `--output` default `human`.

### Approval Points

`item list` without secrets is Read. `item list --show-secrets`, `item view` and `item totp` are Access. Show which item, field or alias is exposed, then wait for a yes. Prefer `pass-cli run` or `pass-cli inject --out-file` when a program needs a value, and never use `item list --show-secrets` in an agent session. `item update`, `item move`, `item trash`, `item untrash` and `item alias create` are Change. Show the exact command, item and target or field, then wait for a yes. `item delete` is Destroy. Show the item ID and say the delete is permanent with no undo, then wait for a yes on that exact item.

### Edge Cases and Known Gaps

`pass-cli item get`, `item read` and `item show` appear in the docs, but binary help lists only `item view`. `--show-secrets` is missing from the docs page and the changelog says version 2.0.3 added it. The docs disagree about `item update` on time fields: one page says time and TOTP fields cannot change, while changelog 2.2.2 says timestamp fields can be updated. Do not promise timestamp updates and test the exact field on the installed version. Field names are case-sensitive in one docs section and custom matching is case-insensitive in another, so use the exact stored spelling and `SectionName.fieldname` for duplicate names. Use the share ID and item ID when names are duplicated. A moved item in another vault gets a new ID, so capture the printed ID and use it for later commands. The docs say `item totp` prints a six digit code for a TOTP field by default and that a text or hidden field ignores the `?totp=` parameter.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Item commands, flags, defaults and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Item list and secret reference checks |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Item aliases, field matching, move ID and secret symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `VAULT_ITEMS` and `COMMAND_LOOKUP` intent signals |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Manual playbook | Checks routing and the Access approval point for a vault operation |
| `cli-proton-pass/manual-testing-playbook/routing-recall/password-generator-flags.md` | Manual playbook | Checks command lookup and the Access point for a generated secret |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Vaults And Items
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `vaults-and-items/item-management.md`

Related references:
- [item-creation.md](item-creation.md) covers creating items
- [item-sharing-and-attachments.md](item-sharing-and-attachments.md) covers sharing items and attachments
