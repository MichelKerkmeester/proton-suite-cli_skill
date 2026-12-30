---
title: "Item creation"
description: "Create Proton Pass logins, notes, cards, WiFi entries, custom items and identities in a vault or folder."
trigger_phrases:
  - "Item creation"
  - "proton pass item create"
  - "create login item"
  - "pass-cli item create"
version: 1.0.0.0
---

# Item creation (pass-cli item create)

## 1. OVERVIEW

Create Proton Pass logins, notes, cards, WiFi entries, custom items and identities in a vault or folder.

Each item type has its own `pass-cli item create` variant. Typed variants take flags for common fields, and custom and identity items take a JSON template. All variants accept `--share-id` or `--vault-name` and `--folder-id`, and most support templates.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli item create login` is Change. It accepts `--title`, `--username`, `--email`, `--password`, `--generate-password[=<SETTINGS>]`, `--generate-passphrase[=<WORD_COUNT>]`, repeatable `--url`, `--share-id`, `--vault-name`, `--folder-id`, `--get-template` and `--from-template <FROM_TEMPLATE>` with `-` for stdin. The docs say title is required unless a template is used. `pass-cli item create note` is Change and accepts `--title`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags. `pass-cli item create credit-card` is Change and accepts `--title`, `--cardholder-name`, `--number`, `--cvv`, `--expiration-date` as `YYYY-MM`, `--pin`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags. `pass-cli item create wifi` is Change and accepts `--title`, `--ssid`, `--password`, `--security` with values `wpa`, `wpa2`, `wpa3`, `wep`, `open` and `none`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags. `pass-cli item create custom` and `pass-cli item create identity` are Change. Both create an item from a JSON template through `--get-template` and `--from-template <FROM_TEMPLATE>` with `-` for stdin, plus `--share-id`, `--vault-name` and `--folder-id`.

### Approval Points

Every item create variant is Change. Show the vault, item title, item type and the fields, then wait for a yes. Do not pass `--password`, `--number`, `--cvv` or `--pin` on the command line when a template file or stdin can carry the value, because those flags leave the value in shell history and the process list. Prefer `--generate-password` or `--generate-passphrase` for a new login secret. Note content can hold a secret, so treat it with the same care.

### Edge Cases and Known Gaps

`--generate-password` settings format is `length,uppercase,symbols` in binary help, while one docs example uses `20,uppercase,symbols` and another uses `16,true,true`. Leave the settings out or create the password with `pass-cli password generate random` and its named flags. `--password` on login and WiFi items, and `--number`, `--cvv` and `--pin` on cards, accept secret values on the command line. The docs say title is required unless a template is used. For login, custom and identity items, `--from-template` accepts a path or `-` for stdin.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Item create variants, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 5 login creation steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Password generator and template symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and secret handling rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/safety/note-with-embedded-instruction.md` | Manual playbook | Checks routing, the Change approval point and content treated as data |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Vaults And Items
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `vaults-and-items/item-creation.md`

Related references:
- [item-management.md](item-management.md) covers listing, viewing and changing items
- [folders.md](folders.md) covers the folder that can hold a new item
