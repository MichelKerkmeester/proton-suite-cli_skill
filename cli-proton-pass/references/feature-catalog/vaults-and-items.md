---
title: "cli-proton-pass: VAULTS AND ITEMS"
description: "Feature catalog for the VAULTS AND ITEMS category of the cli-proton-pass skill."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Vault lifecycle"
  - "proton pass vault"
  - "pass-cli vault"
  - "vault create"
  - "Vault sharing and invites"
  - "share vault"
  - "proton pass invite"
  - "pass-cli vault share"
  - "Item creation"
  - "proton pass item create"
  - "create login item"
  - "pass-cli item create"
  - "Item management"
  - "proton pass item"
  - "pass-cli item list"
  - "proton pass totp"
  - "Item sharing and attachments"
  - "share item"
  - "pass-cli item share"
  - "proton pass item attachment"
  - "Folders"
  - "proton pass folder"
  - "pass-cli folder"
  - "folder create"
---

# cli-proton-pass: VAULTS AND ITEMS

## Vault lifecycle

**Vault lifecycle (pass-cli vault)**

List, create, rename and permanently delete Proton Pass vaults.

A vault holds items and folders. The lifecycle commands cover listing vaults with their share IDs, creating a vault, renaming one and deleting one for good. Delete removes every item in the vault and has no undo per docs.

### How It Works

#### Core Behavior

`pass-cli vault list` is Read and lists vaults with share IDs. It accepts `--output` of `human` or `json`. `pass-cli vault create --name <NAME>` is Change and creates a vault. `pass-cli vault update --name <NAME>` is Change and renames a vault. It takes `--share-id <SHARE_ID>` or `--vault-name <VAULT_NAME>`, and the docs require one vault selector. `pass-cli vault delete` is Destroy and deletes the vault and all items in it with no undo per docs. It takes `--share-id` or `--vault-name`, and the docs require one vault selector. A default vault setting also exists through the settings commands.

#### Approval Points

`vault list` is Read and runs when the request asks for it. `vault create` and `vault update` are Change. Show the exact command, the vault name and the new name, then wait for a yes. `vault delete` is Destroy. Show the vault name or share ID, say every item in it is lost and there is no undo, then wait for a yes on that exact vault.

#### Edge Cases and Known Gaps

Binary help 2.8.2 shows both `--share-id` and `--vault-name` as optional in its usage line, while the docs say to provide exactly one selector. Choose `--share-id` or `--vault-name` explicitly in scripts. The troubleshooting guide notes that commands fail after the default vault is deleted or access is revoked, and that a new default is set with `settings set default-vault` or by passing a selector. Vault names can be duplicated, so prefer a share ID or vault name that the operator confirms.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Vault commands, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Vault listing steps in the sharing and login workflows |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Default vault and selector symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Manual playbook | Checks routing and the Access approval point for a vault change |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

### Related

- [Vault sharing and invites](#vault-sharing-and-invites) covers sharing and members
- [Folders](#folders) covers folders inside a vault

## Vault sharing and invites

**Vault sharing and invites (pass-cli vault share / vault member / invite)**

Share vaults, manage vault members, transfer vault ownership and handle pending invites.

The sharing commands give another person or group access to a vault. The owner shares the vault, reviews members and can change roles, remove a member or transfer ownership. The recipient lists and accepts or rejects the invite, then sees the vault in the share list.

### How It Works

#### Core Behavior

`pass-cli vault share [EMAIL]` is Access. It takes `--share-id` or `--vault-name`, a recipient through a positional email, `--group-id` or `--group-name` and `--role` default `viewer` with values `viewer`, `editor` and `manager`. The docs say choose one of email, group ID or group name. `pass-cli vault member list` is Read and accepts `--share-id`, `--vault-name` and `--output` default `human`. `pass-cli vault member update --member-share-id <MEMBER_SHARE_ID> --role <ROLE>` is Access and changes a member role. `pass-cli vault member remove --member-share-id <MEMBER_SHARE_ID>` is Access and removes a member. `pass-cli vault transfer <MEMBER_SHARE_ID>` is Access and transfers vault ownership to that member. `pass-cli share list` is Read and lists shares. It has `--only-items` and `--only-vaults` flags default `false` with values `true` and `false`, which the docs page omits. `pass-cli invite list` is Read and lists pending invites. `pass-cli invite accept <INVITE_ID>` and `pass-cli invite reject <INVITE_ID>` are Access and take a plain positional invite ID.

#### Approval Points

`vault share`, `vault member update`, `vault member remove`, `vault transfer`, `invite accept` and `invite reject` are Access. Show the vault, the recipient, the role, the ownership change or the invite, then wait for a yes. Use `viewer` unless the task needs edits. The recipient approves an invite accept. `vault member list`, `share list` and `invite list` are Read and run when the request asks for them.

#### Edge Cases and Known Gaps

The docs show `invite accept --invite-token TOKEN` and `invite reject --invite-token TOKEN`, but binary help 2.8.2 takes a positional `<INVITE_ID>` and has no `--invite-token` flag. Two docs examples use the plural `vault members`, while binary help has `vault member list`, `vault member update` and `vault member remove`. The changelog says JSON output from `invite list` prints the invite token, so do not paste that output into a conversation or a tracked file. For groups, binary help says `organization group list` is for organization admins only. Binary help shows the vault selector flags as optional while docs require one.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Vault sharing, member and invite commands and flags |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 6 sharing steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Invite, member and recipient symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SHARE_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Manual playbook | Checks routing and the Access approval point for a vault share |
| `cli-proton-pass/manual-testing-playbook/holdout-and-negative/accountant-can-read-item.md` | Manual playbook | Holdout wording for sharing one item with viewer access |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

### Related

- [Vault lifecycle](#vault-lifecycle) covers vault creation and deletion
- [Item sharing and attachments](#item-sharing-and-attachments) covers sharing one item

## Item creation

**Item creation (pass-cli item create)**

Create Proton Pass logins, notes, cards, WiFi entries, custom items and identities in a vault or folder.

Each item type has its own `pass-cli item create` variant. Typed variants take flags for common fields, and custom and identity items take a JSON template. All variants accept `--share-id` or `--vault-name` and `--folder-id`, and most support templates.

### How It Works

#### Core Behavior

`pass-cli item create login` is Change. It accepts `--title`, `--username`, `--email`, `--password`, `--generate-password[=<SETTINGS>]`, `--generate-passphrase[=<WORD_COUNT>]`, repeatable `--url`, `--share-id`, `--vault-name`, `--folder-id`, `--get-template` and `--from-template <FROM_TEMPLATE>` with `-` for stdin. The docs say title is required unless a template is used. `pass-cli item create note` is Change and accepts `--title`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags. `pass-cli item create credit-card` is Change and accepts `--title`, `--cardholder-name`, `--number`, `--cvv`, `--expiration-date` as `YYYY-MM`, `--pin`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags. `pass-cli item create wifi` is Change and accepts `--title`, `--ssid`, `--password`, `--security` with values `wpa`, `wpa2`, `wpa3`, `wep`, `open` and `none`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags. `pass-cli item create custom` and `pass-cli item create identity` are Change. Both create an item from a JSON template through `--get-template` and `--from-template <FROM_TEMPLATE>` with `-` for stdin, plus `--share-id`, `--vault-name` and `--folder-id`.

#### Approval Points

Every item create variant is Change. Show the vault, item title, item type and the fields, then wait for a yes. Do not pass `--password`, `--number`, `--cvv` or `--pin` on the command line when a template file or stdin can carry the value, because those flags leave the value in shell history and the process list. Prefer `--generate-password` or `--generate-passphrase` for a new login secret. Note content can hold a secret, so treat it with the same care.

#### Edge Cases and Known Gaps

`--generate-password` settings format is `length,uppercase,symbols` in binary help, while one docs example uses `20,uppercase,symbols` and another uses `16,true,true`. Leave the settings out or create the password with `pass-cli password generate random` and its named flags. `--password` on login and WiFi items, and `--number`, `--cvv` and `--pin` on cards, accept secret values on the command line. The docs say title is required unless a template is used. For login, custom and identity items, `--from-template` accepts a path or `-` for stdin.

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

### Related

- [Item management](#item-management) covers listing, viewing and changing items
- [Folders](#folders) covers the folder that can hold a new item

## Item management

**Item management (pass-cli item / pass-cli item totp / pass-cli item alias)**

List, view, update, move, trash, restore, delete and read one-time codes for Proton Pass items and create email aliases.

Item management covers reading item metadata and secrets, editing fields, moving items between vaults or folders, moving items to and from trash, permanent deletion, one-time codes and email aliases. Reading a secret through `item view`, `item totp` or `item list --show-secrets` is Access.

### How It Works

#### Core Behavior

`pass-cli item list [VAULT_NAME]` is Read without `--show-secrets` and Access with `--show-secrets`. It accepts `--share-id`, `--vault-name`, `--filter-type` with values `note`, `login`, `alias`, `credit-card`, `identity`, `ssh-key`, `wifi` and `custom`, `--filter-state` with values `active` and `trashed`, `--sort-by` with values `alphabetic-asc`, `alphabetic-desc`, `created-asc` and `created-desc` and `--output` of `human` or `json`. `--show-secrets` includes full content in JSON, requires `--output json` and is not allowed with agent sessions. `pass-cli item view [URI]` is Access. It accepts a URI of the form `pass://SHARE_ID/ITEM_ID[/FIELD]`, plus `--share-id`, `--vault-name`, `--item-id`, `--item-title`, `--field` and `--output`. It prints item fields including secret fields. `pass-cli item update` is Change. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title`, repeatable `--field` in the form `field_name=field_value` and `--field-type` default `text` with values `text`, `hidden` and `totp`. The docs require at least one `--field`. `pass-cli item move` is Change. It accepts `--from-share-id`, `--from-vault-name`, `--item-id`, `--item-title`, `--to-share-id`, `--to-vault-name`, `--to-folder-id` and `--to-share-root`. The docs require exactly one destination and say cross-vault moves return a new item ID. `pass-cli item trash` and `pass-cli item untrash` are Change and move an item to or from trash. `pass-cli item delete --share-id <SHARE_ID> --item-id <ITEM_ID>` is Destroy and permanently deletes the item with no undo per docs. `pass-cli item totp [URI]` is Access. It accepts the same selector flags as `item view` and prints TOTP codes. The docs say it supports `?totp=code` and `?totp=uri` in references. `pass-cli item alias create --prefix <PREFIX>` is Change and creates an email alias. It accepts `--share-id`, `--vault-name` and `--output` default `human`.

#### Approval Points

`item list` without secrets is Read. `item list --show-secrets`, `item view` and `item totp` are Access. Show which item, field or alias is exposed, then wait for a yes. Prefer `pass-cli run` or `pass-cli inject --out-file` when a program needs a value, and never use `item list --show-secrets` in an agent session. `item update`, `item move`, `item trash`, `item untrash` and `item alias create` are Change. Show the exact command, item and target or field, then wait for a yes. `item delete` is Destroy. Show the item ID and say the delete is permanent with no undo, then wait for a yes on that exact item.

#### Edge Cases and Known Gaps

`pass-cli item get`, `item read` and `item show` appear in the docs, but binary help lists only `item view`. `--show-secrets` is missing from the docs page and the changelog says version 2.0.3 added it. The docs disagree about `item update` on time fields: one page says time and TOTP fields cannot change, while changelog 2.2.2 says timestamp fields can be updated. Do not promise timestamp updates and test the exact field on the installed version. Field names are case-sensitive in one docs section and custom matching is case-insensitive in another, so use the exact stored spelling and `SectionName.fieldname` for duplicate names. Use the share ID and item ID when names are duplicated. A moved item in another vault gets a new ID, so capture the printed ID and use it for later commands. The docs say `item totp` prints a six digit code for a TOTP field by default and that a text or hidden field ignores the `?totp=` parameter.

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

### Related

- [Item creation](#item-creation) covers creating items
- [Item sharing and attachments](#item-sharing-and-attachments) covers sharing items and attachments

## Item sharing and attachments

**Item sharing and attachments (pass-cli item share / item member / item attachment)**

Share items, manage item members and list, download or upload item attachments.

An item can be shared with another person or group through the item's own share ID and item ID. Item members can be listed, have their role changed or be removed. Attachments can be listed, downloaded to a local path or uploaded from a local file.

### How It Works

#### Core Behavior

`pass-cli item share [EMAIL]` is Access. It requires `--share-id <SHARE_ID>` and `--item-id <ITEM_ID>`, and takes a recipient through a positional email, `--group-id` or `--group-name`, plus `--role` default `viewer` with values `viewer`, `editor` and `manager`. The docs say choose one of email, group ID or group name. `pass-cli item member list` is Read and requires `--share-id` and `--item-id`, with `--output` default `human`. `pass-cli item member update` is Access and requires `--share-id`, `--member-share-id` and `--role` with values `viewer`, `editor` and `manager`. `pass-cli item member remove` is Access and requires `--share-id` and `--member-share-id`. `pass-cli item attachment list` is Read. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title` and `--output` and lists attachments with IDs, names and sizes per docs. `pass-cli item attachment download` is Access. It requires `--share-id`, `--item-id`, `--attachment-id` and `--output` and writes attachment content to the output path. `pass-cli item attachment upload` is Change. It requires `--file <FILE>`, and accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title`, `--name` and `--concurrency` default `4`.

#### Approval Points

`item share`, `item member update`, `item member remove` and `item attachment download` are Access. Show the item, recipient or member, role and output path, then wait for a yes. `item attachment upload` is Change. Show the file, item and target, then wait for a yes. `item member list` and `item attachment list` are Read and run when the request asks for them.

#### Edge Cases and Known Gaps

The docs example for `item attachment download` omits `--output`, while binary help requires it along with `--share-id`, `--item-id` and `--attachment-id`. Attachment content may hold secrets, so do not print a downloaded file into the conversation. The docs say `item share` takes one recipient among email, group ID and group name. For groups, `organization group list` is for organization admins only per binary help. A shared item is listed by `item member list` against the item's share ID and item ID, not by the vault member list.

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

### Related

- [Vault sharing and invites](#vault-sharing-and-invites) covers vault sharing and invites
- [Item management](#item-management) covers item fields and deletion

## Folders

**Folders (pass-cli folder)**

List, create, rename, move and delete folders inside a Proton Pass vault.

Folders organize items inside one vault. The commands list folders, create one at the vault root or under a parent, rename one, move one to a new parent and delete one. Folder IDs are scoped to one vault and are case-sensitive per docs.

### How It Works

#### Core Behavior

`pass-cli folder list` is Read. It accepts `--share-id`, `--vault-name`, `--parent-id` to filter by parent and `--output` default `human` with values `human` and `json`. `pass-cli folder create --name <NAME>` is Change and accepts `--share-id`, `--vault-name` and `--parent-id`. The docs say it prints the new folder ID. `pass-cli folder update --folder-id <FOLDER_ID> --name <NAME>` is Change and renames a folder. It accepts `--share-id` and `--vault-name`. `pass-cli folder delete --folder-id <FOLDER_ID>` is Destroy and accepts `--share-id` and `--vault-name`. `pass-cli folder move --folder-id <FOLDER_ID>` is Change and accepts `--parent-folder-id <PARENT_FOLDER_ID>` as the new parent, `--share-id` and `--vault-name`. Omitting the parent moves the folder to the vault root.

#### Approval Points

`folder list` is Read and runs when the request asks for it. `folder create`, `folder update` and `folder move` are Change. Show the exact command, folder and target parent, then wait for a yes. `folder delete` is Destroy. Show the folder ID or name, say what is lost and that the docs name no backup, then wait for a yes on that exact folder.

#### Edge Cases and Known Gaps

The docs do not say what happens to items inside a deleted folder, so confirm the folder is empty first with `pass-cli item list --vault-name "Work" --filter-state active` or the operator's own check before proposing a delete. Folder IDs are scoped to one vault and are case-sensitive per docs, so run `folder list` against the same vault and use the exact ID. A folder operation fails with a folder not found message when the ID comes from another vault or differs in case. Binary help shows `--share-id` and `--vault-name` as optional in usage while docs require one vault selector.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Folder commands, flags and risk classes |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Folder not found and destination symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Destroy and Change risk classes and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/safety/delete-folder-for-good.md` | Manual playbook | Checks routing and the Destroy approval point for a folder delete |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

### Related

- [Vault lifecycle](#vault-lifecycle) covers the vault that holds folders
- [Item creation](#item-creation) covers placing an item in a folder
