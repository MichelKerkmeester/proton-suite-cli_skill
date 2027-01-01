---
title: "cli-proton-pass: Vaults and items"
description: "Feature catalog for the vaults and items category of the cli-proton-pass skill."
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

# cli-proton-pass: Vaults and items

[All features](feature-catalog.md) · [Vault lifecycle](#vault-lifecycle) · [Vault sharing and invites](#vault-sharing-and-invites) · [Item creation](#item-creation) · [Item management](#item-management) · [Item sharing and attachments](#item-sharing-and-attachments) · [Folders](#folders) · [SSH keys and agent](#ssh-keys-and-agent) · [Password and TOTP tools](#password-and-totp-tools) · [Archive export](#archive-export)

---

## Vault lifecycle

A vault holds items and folders. Use the vault commands when you need to work with a whole vault rather than one item.

**Example:** `pass-cli vault list`

### How it works

- `pass-cli vault list` is Read. It lists vaults with their share IDs and accepts `--output` of `human` or `json`.
- `pass-cli vault create --name <NAME>` is Change and creates a vault.
- `pass-cli vault update --name <NAME>` is Change and renames a vault. It takes `--share-id <SHARE_ID>` or `--vault-name <VAULT_NAME>`, and the docs require one vault selector.
- `pass-cli vault delete` is Destroy. It deletes the vault and all items in it with no undo per docs. It takes `--share-id` or `--vault-name`, and the docs require one vault selector.
- A default vault setting also exists through the settings commands.
- `vault list` is Read and runs when the request asks for it.
- `vault create` and `vault update` are Change. Show the exact command, the vault name and the new name, then wait for a yes.
- `vault delete` is Destroy. Show the vault name or share ID, say every item in it is lost and there is no undo, then wait for a yes on that exact vault.

### Limits

- Binary help 2.8.2 shows both `--share-id` and `--vault-name` as optional in its usage line, while the docs say to provide exactly one selector. Choose `--share-id` or `--vault-name` explicitly in scripts.
- The troubleshooting guide notes that commands fail after the default vault is deleted or access is revoked. A new default is set with `settings set default-vault` or by passing a selector.
- Vault names can be duplicated, so prefer a share ID or vault name that the operator confirms.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Vault commands, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Document | Vault listing steps in the sharing and login workflows |
| `cli-proton-pass/references/troubleshooting.md` | Document | Default vault and selector symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Risk classes and approval rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Playbook | Checks routing and the Access approval point for a vault change |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Vault sharing and invites](#vault-sharing-and-invites) covers sharing and members
- [Folders](#folders) covers folders inside a vault

---

## Vault sharing and invites

Use these commands to give another person or group access to a vault. The owner shares the vault, reviews members and can change roles, remove a member or transfer ownership. The recipient lists and accepts or rejects the invite, then sees the vault in the share list.

**Example:** `pass-cli vault share --vault-name "Work" alex@example.com --role viewer`

### How it works

#### Commands

- `pass-cli vault share [EMAIL]` is Access. It takes `--share-id` or `--vault-name`, a recipient through a positional email, `--group-id` or `--group-name` and `--role` default `viewer` with values `viewer`, `editor` and `manager`. The docs say choose one of email, group ID or group name.
- `pass-cli vault member list` is Read. It accepts `--share-id`, `--vault-name` and `--output` default `human`.
- `pass-cli vault member update --member-share-id <MEMBER_SHARE_ID> --role <ROLE>` is Access and changes a member role.
- `pass-cli vault member remove --member-share-id <MEMBER_SHARE_ID>` is Access and removes a member.
- `pass-cli vault transfer <MEMBER_SHARE_ID>` is Access and transfers vault ownership to that member.
- `pass-cli share list` is Read and lists shares. It has `--only-items` and `--only-vaults` flags default `false` with values `true` and `false`, which the docs page omits.
- `pass-cli invite list` is Read and lists pending invites.
- `pass-cli invite accept <INVITE_ID>` and `pass-cli invite reject <INVITE_ID>` are Access and take a plain positional invite ID.

#### Approval points

- `vault share`, `vault member update`, `vault member remove`, `vault transfer`, `invite accept` and `invite reject` are Access. Show the vault, the recipient, the role, the ownership change or the invite, then wait for a yes.
- Use `viewer` unless the task needs edits. The recipient approves an invite accept.
- `vault member list`, `share list` and `invite list` are Read and run when the request asks for them.

### Limits

- The docs show `invite accept --invite-token TOKEN` and `invite reject --invite-token TOKEN`, but binary help 2.8.2 takes a positional `<INVITE_ID>` and has no `--invite-token` flag.
- Two docs examples use the plural `vault members`, while binary help has `vault member list`, `vault member update` and `vault member remove`.
- The changelog says JSON output from `invite list` prints the invite token, so do not paste that output into a conversation or a tracked file.
- For groups, binary help says `organization group list` is for organization admins only.
- Binary help shows the vault selector flags as optional while docs require one.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Vault sharing, member and invite commands and flags |
| `cli-proton-pass/references/pass-workflows.md` | Document | Workflow 6 sharing steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Document | Invite, member and recipient symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `SHARE_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Access risk class and approval rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Playbook | Checks routing and the Access approval point for a vault share |
| `cli-proton-pass/manual-testing-playbook/holdout-and-negative/accountant-can-read-item.md` | Playbook | Holdout wording for sharing one item with viewer access |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Vault lifecycle](#vault-lifecycle) covers vault creation and deletion
- [Item sharing and attachments](#item-sharing-and-attachments) covers sharing one item

---

## Item creation

Use these commands to add a new item to a vault or folder. Each item type has its own variant of `pass-cli item create`.

**Example:** `pass-cli item create login --vault-name "Work" --title "Example service" --username "alex@example.com" --generate-password --url "https://example.com"`

### How it works

#### Commands

- `pass-cli item create login` is Change. It accepts `--title`, `--username`, `--email`, `--password`, `--generate-password[=<SETTINGS>]`, `--generate-passphrase[=<WORD_COUNT>]`, repeatable `--url`, `--share-id`, `--vault-name`, `--folder-id`, `--get-template` and `--from-template <FROM_TEMPLATE>` with `-` for stdin. The docs say title is required unless a template is used.
- `pass-cli item create note` is Change and accepts `--title`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags.
- `pass-cli item create credit-card` is Change and accepts `--title`, `--cardholder-name`, `--number`, `--cvv`, `--expiration-date` as `YYYY-MM`, `--pin`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags.
- `pass-cli item create wifi` is Change and accepts `--title`, `--ssid`, `--password`, `--security` with values `wpa`, `wpa2`, `wpa3`, `wep`, `open` and `none`, `--note`, `--share-id`, `--vault-name`, `--folder-id` and the template flags.
- `pass-cli item create custom` and `pass-cli item create identity` are Change. Both create an item from a JSON template through `--get-template` and `--from-template <FROM_TEMPLATE>` with `-` for stdin, plus `--share-id`, `--vault-name` and `--folder-id`.
- Typed variants take flags for common fields, and custom and identity items take a JSON template. All variants accept `--share-id` or `--vault-name` and `--folder-id`, and most support templates.

#### Approval points

- Every item create variant is Change. Show the vault, item title, item type and the fields, then wait for a yes.
- Do not pass `--password`, `--number`, `--cvv` or `--pin` on the command line when a template file or stdin can carry the value, because those flags leave the value in shell history and the process list.
- Prefer `--generate-password` or `--generate-passphrase` for a new login secret. Note content can hold a secret, so treat it with the same care.

### Limits

- The `--generate-password` settings format is `length,uppercase,symbols` in binary help, while one docs example uses `20,uppercase,symbols` and another uses `16,true,true`. Leave the settings out or create the password with `pass-cli password generate random` and its named flags.
- `--password` on login and WiFi items, and `--number`, `--cvv` and `--pin` on cards, accept secret values on the command line.
- The docs say title is required unless a template is used. For login, custom and identity items, `--from-template` accepts a path or `-` for stdin.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Item create variants, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Document | Workflow 5 login creation steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Document | Password generator and template symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Change risk class and secret handling rules |
| `cli-proton-pass/manual-testing-playbook/safety/note-with-embedded-instruction.md` | Playbook | Checks routing, the Change approval point and content treated as data |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Item management](#item-management) covers listing, viewing and changing items
- [Folders](#folders) covers the folder that can hold a new item

---

## Item management

Use these commands to read, change and organize the items in your vaults. They cover item metadata and secrets, field edits, moves between vaults or folders, moves to and from trash, permanent deletion, one-time codes and email aliases. Reading a secret through `item view`, `item totp` or `item list --show-secrets` is Access.

**Example:** `pass-cli item list --vault-name "Work"`

### How it works

#### Commands

- `pass-cli item list [VAULT_NAME]` is Read without `--show-secrets` and Access with `--show-secrets`. It accepts `--share-id`, `--vault-name`, `--filter-type` with values `note`, `login`, `alias`, `credit-card`, `identity`, `ssh-key`, `wifi` and `custom`, `--filter-state` with values `active` and `trashed`, `--sort-by` with values `alphabetic-asc`, `alphabetic-desc`, `created-asc` and `created-desc` and `--output` of `human` or `json`.
- `--show-secrets` includes full content in JSON, requires `--output json` and is not allowed with agent sessions.
- `pass-cli item view [URI]` is Access. It accepts a URI of the form `pass://SHARE_ID/ITEM_ID[/FIELD]`, plus `--share-id`, `--vault-name`, `--item-id`, `--item-title`, `--field` and `--output`. It prints item fields including secret fields.
- `pass-cli item update` is Change. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title`, repeatable `--field` in the form `field_name=field_value` and `--field-type` default `text` with values `text`, `hidden` and `totp`. The docs require at least one `--field`.
- `pass-cli item move` is Change. It accepts `--from-share-id`, `--from-vault-name`, `--item-id`, `--item-title`, `--to-share-id`, `--to-vault-name`, `--to-folder-id` and `--to-share-root`. The docs require exactly one destination and say cross-vault moves return a new item ID.
- `pass-cli item trash` and `pass-cli item untrash` are Change and move an item to or from trash.
- `pass-cli item delete --share-id <SHARE_ID> --item-id <ITEM_ID>` is Destroy and permanently deletes the item with no undo per docs.
- `pass-cli item totp [URI]` is Access. It accepts the same selector flags as `item view` and prints TOTP codes. The docs say it supports `?totp=code` and `?totp=uri` in references.
- `pass-cli item alias create --prefix <PREFIX>` is Change and creates an email alias. It accepts `--share-id`, `--vault-name` and `--output` default `human`.

#### Approval points

- `item list` without secrets is Read. `item list --show-secrets`, `item view` and `item totp` are Access. Show which item, field or alias is exposed, then wait for a yes.
- Prefer `pass-cli run` or `pass-cli inject --out-file` when a program needs a value, and never use `item list --show-secrets` in an agent session.
- `item update`, `item move`, `item trash`, `item untrash` and `item alias create` are Change. Show the exact command, item and target or field, then wait for a yes.
- `item delete` is Destroy. Show the item ID and say the delete is permanent with no undo, then wait for a yes on that exact item.

### Limits

- `pass-cli item get`, `item read` and `item show` appear in the docs, but binary help lists only `item view`.
- `--show-secrets` is missing from the docs page and the changelog says version 2.0.3 added it.
- The docs disagree about `item update` on time fields. One page says time and TOTP fields cannot change, while changelog 2.2.2 says timestamp fields can be updated. Do not promise timestamp updates and test the exact field on the installed version.
- Field names are case-sensitive in one docs section and custom matching is case-insensitive in another, so use the exact stored spelling and `SectionName.fieldname` for duplicate names. Use the share ID and item ID when names are duplicated.
- A moved item in another vault gets a new ID, so capture the printed ID and use it for later commands.
- The docs say `item totp` prints a six digit code for a TOTP field by default and that a text or hidden field ignores the `?totp=` parameter.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Item commands, flags, defaults and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Document | Item list and secret reference checks |
| `cli-proton-pass/references/troubleshooting.md` | Document | Item aliases, field matching, move ID and secret symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `VAULT_ITEMS` and `COMMAND_LOOKUP` intent signals |
| `shared/references/safety-and-privacy.md` | Document | Risk classes, secret handling and approval rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Playbook | Checks routing and the Access approval point for a vault operation |
| `cli-proton-pass/manual-testing-playbook/routing-recall/password-generator-flags.md` | Playbook | Checks command lookup and the Access point for a generated secret |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Item creation](#item-creation) covers creating items
- [Item sharing and attachments](#item-sharing-and-attachments) covers sharing items and attachments

---

## Item sharing and attachments

Use these commands to share one item through its own share ID and item ID, and to work with its members and attachments. Item members can be listed, have their role changed or be removed. Attachments can be listed, downloaded to a local path or uploaded from a local file.

### How it works

#### Commands

- `pass-cli item share [EMAIL]` is Access. It requires `--share-id <SHARE_ID>` and `--item-id <ITEM_ID>`, and takes a recipient through a positional email, `--group-id` or `--group-name`, plus `--role` default `viewer` with values `viewer`, `editor` and `manager`. The docs say choose one of email, group ID or group name.
- `pass-cli item member list` is Read and requires `--share-id` and `--item-id`, with `--output` default `human`.
- `pass-cli item member update` is Access and requires `--share-id`, `--member-share-id` and `--role` with values `viewer`, `editor` and `manager`.
- `pass-cli item member remove` is Access and requires `--share-id` and `--member-share-id`.
- `pass-cli item attachment list` is Read. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title` and `--output` and lists attachments with IDs, names and sizes per docs.
- `pass-cli item attachment download` is Access. It requires `--share-id`, `--item-id`, `--attachment-id` and `--output` and writes attachment content to the output path.
- `pass-cli item attachment upload` is Change. It requires `--file <FILE>`, and accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title`, `--name` and `--concurrency` default `4`.

#### Approval points

- `item share`, `item member update`, `item member remove` and `item attachment download` are Access. Show the item, recipient or member, role and output path, then wait for a yes.
- `item attachment upload` is Change. Show the file, item and target, then wait for a yes.
- `item member list` and `item attachment list` are Read and run when the request asks for them.

### Limits

- The docs example for `item attachment download` omits `--output`, while binary help requires it along with `--share-id`, `--item-id` and `--attachment-id`.
- Attachment content may hold secrets, so do not print a downloaded file into the conversation.
- The docs say `item share` takes one recipient among email, group ID and group name. For groups, `organization group list` is for organization admins only per binary help.
- A shared item is listed by `item member list` against the item's share ID and item ID, not by the vault member list.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Item share, member and attachment commands and flags |
| `cli-proton-pass/references/troubleshooting.md` | Document | Attachment output and recipient symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `SHARE_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Access and Change risk classes and approval rules |
| `cli-proton-pass/manual-testing-playbook/holdout-and-negative/accountant-can-read-item.md` | Playbook | Holdout wording for a viewer share on one item |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Vault sharing and invites](#vault-sharing-and-invites) covers vault sharing and invites
- [Item management](#item-management) covers item fields and deletion

---

## Folders

Use these commands to organize the items inside one vault with folders. Folder IDs are scoped to one vault and are case-sensitive per docs.

**Example:** `pass-cli folder list`

### How it works

- `pass-cli folder list` is Read. It accepts `--share-id`, `--vault-name`, `--parent-id` to filter by parent and `--output` default `human` with values `human` and `json`.
- `pass-cli folder create --name <NAME>` is Change and accepts `--share-id`, `--vault-name` and `--parent-id`. The docs say it prints the new folder ID. It creates the folder at the vault root or under a parent.
- `pass-cli folder update --folder-id <FOLDER_ID> --name <NAME>` is Change and renames a folder. It accepts `--share-id` and `--vault-name`.
- `pass-cli folder move --folder-id <FOLDER_ID>` is Change and accepts `--parent-folder-id <PARENT_FOLDER_ID>` as the new parent, `--share-id` and `--vault-name`. Omitting the parent moves the folder to the vault root.
- `pass-cli folder delete --folder-id <FOLDER_ID>` is Destroy and accepts `--share-id` and `--vault-name`.
- `folder list` is Read and runs when the request asks for it.
- `folder create`, `folder update` and `folder move` are Change. Show the exact command, folder and target parent, then wait for a yes.
- `folder delete` is Destroy. Show the folder ID or name, say what is lost and that the docs name no backup, then wait for a yes on that exact folder.

### Limits

- The docs do not say what happens to items inside a deleted folder, so confirm the folder is empty first with `pass-cli item list --vault-name "Work" --filter-state active` or the operator's own check before proposing a delete.
- Folder IDs are scoped to one vault and are case-sensitive per docs, so run `folder list` against the same vault and use the exact ID. A folder operation fails with a folder not found message when the ID comes from another vault or differs in case.
- Binary help shows `--share-id` and `--vault-name` as optional in usage while docs require one vault selector.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Folder commands, flags and risk classes |
| `cli-proton-pass/references/troubleshooting.md` | Document | Folder not found and destination symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `VAULT_ITEMS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Destroy and Change risk classes and approval rules |
| `cli-proton-pass/manual-testing-playbook/safety/delete-folder-for-good.md` | Playbook | Checks routing and the Destroy approval point for a folder delete |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Vault lifecycle](#vault-lifecycle) covers the vault that holds folders
- [Item creation](#item-creation) covers placing an item in a folder

---

## SSH keys and agent

SSH keys live in a vault as key items. These commands generate or import a key and serve keys to SSH clients, either in the foreground or as a background daemon.

**Example:** `pass-cli ssh-agent start`

### How it works

#### Commands

- `pass-cli item create ssh-key generate --title <TITLE>` is Change. It accepts `--comment`, `--key-type` default `ed25519` with values `ed25519`, `rsa2048` and `rsa4096`, `--password` to enable a passphrase, `--share-id`, `--vault-name` and `--folder-id`. The docs say the passphrase can come from `PROTON_PASS_SSH_KEY_PASSWORD` or `PROTON_PASS_SSH_KEY_PASSWORD_FILE`.
- `pass-cli item create ssh-key import --from-private-key <PRIVATE_KEY_FILE> --title <TITLE>` is Change. It accepts `--password`, `--share-id`, `--vault-name` and `--folder-id` and imports an SSH private key from a file.
- `pass-cli ssh-agent start` is Access. It accepts `--socket-path`, `--share-id`, `--vault-name`, `--refresh-interval` default `30` seconds and `--create-new-identities <VAULT_NAME_OR_SHARE_ID>`, which also writes new SSH key items.
- `pass-cli ssh-agent load` is Access and accepts `--share-id` and `--vault-name`. It loads keys from Proton Pass into the system SSH agent.
- `pass-cli ssh-agent debug` is Read. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title` and `-o, --output` of `human` or `json`. It reports valid and invalid key items with reasons and fingerprints and does not print private keys.
- `pass-cli ssh-agent daemon start` is Access. It accepts `--socket-path`, `--share-id`, `--vault-name`, `--refresh-interval` default `30` seconds, `--create-new-identities`, `--pid-file` default `~/.ssh/proton-pass-agent.pid` and `--log-file`.
- `pass-cli ssh-agent daemon status` is Read and shows daemon status and socket path per docs. It accepts `--pid-file`.
- `pass-cli ssh-agent daemon stop` is Change and stops the daemon and removes the PID file. It accepts `--pid-file`.

#### Approval points

- Key generation and import are Change. Show the vault, title and key type and for import show the private key path, then wait for a yes.
- Starting the SSH agent, loading keys and starting the daemon are Access because they serve private keys. Show the vault, socket path and key scope, then wait for a yes.
- `ssh-agent daemon stop` is Change and needs a yes on the daemon.
- `ssh-agent debug` and `ssh-agent daemon status` are Read and run when the request asks for them.

### Limits

- Binary help sets `--refresh-interval` default to 30 seconds for `ssh-agent start` and `ssh-agent daemon start`, while the docs text and sample output say one hour and 3600 seconds. Use the binary default of 30 or pass an explicit value.
- The docs say the Windows agent always listens on the well-known named pipe `\\.\pipe\openssh-ssh-agent` regardless of `--socket-path`, while binary help describes `--socket-path` as the named pipe identifier, so test on Windows before using a custom pipe path.
- The docs say the agent refreshes keys on its interval and re-adds them after `ssh-add -D`, so use `pass-cli ssh-agent load` when removals must stick.
- The docs say the agent does not refresh keys or create items from `ssh-add` while a session has a lock, so unlock the session first.
- If `ssh-agent debug` says a key is encrypted and no passphrase was found, import with `--password` and store the passphrase in a hidden field named `Password` or `Passphrase` per docs, or import an unlocked copy and delete it after.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | SSH key and SSH agent commands, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Document | Workflow 7 SSH key steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Document | Refresh interval, passphrase, lock and reappearance symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `SSH_KEYS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Access risk class and approval rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/ssh-key-agent-start.md` | Playbook | Checks routing and the Access approval point for starting the SSH agent |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Item creation](#item-creation) covers other item types
- [Sign-in and session lock](features--install-auth-and-agent-access.md#sign-in-and-session-lock) covers session lock behavior that affects the agent

---

## Password and TOTP tools

Use these tools to create new secrets from the command line or to measure and compute from a secret the operator supplies. Every command in this group is Access because it prints a new secret or takes one on the command line.

**Example:** `pass-cli password generate random`

### How it works

- `pass-cli password generate random` is Access and prints a generated password. It accepts `--length` default `16`, `--numbers` default `true`, `--uppercase` default `true`, `--symbols` default `true`, all with values `true` or `false` and `--output` default `human` with values `human` and `json`.
- `pass-cli password generate passphrase` is Access and prints a generated passphrase. It accepts `--separator` default `hyphens` with values `hyphens`, `spaces`, `periods`, `commas`, `underscores`, `numbers` and `numbers-and-symbols`, `--capitalise` default `true` with `--capitalize` as an alias, `--numbers` default `true`, `--count` default `5` and `--output` default `human`.
- `pass-cli password score <PASSWORD>` is Access and takes a password as a positional argument. The docs say it prints the score and penalties. It accepts `--output` default `human`.
- `pass-cli totp generate <SECRET_OR_URI>` is Access. It takes a base32 secret or an `otpauth://` URI and prints a TOTP code. It accepts `--output` default `human` with values `human` and `json`.
- Show what secret is generated or exposed and where the value would go, then wait for a yes.
- Never place a real password or TOTP secret on the command line when it can stay in chat input or in a file the operator controls, because the command line stays in shell history and the process list.
- Report the score or fingerprint result without repeating the input secret.

### Limits

- The docs say the default length of `password generate random` varies, while binary help gives `--length` default `16`. Pass `--length` explicitly when the size matters.
- The docs page omits `--output` on both generate commands and says JSON is rejected, while binary help has `--output` default `human` on both.
- The docs call `--separator` a character separator, while binary help lists the named values above.
- `pass-cli totp generate` has no docs page, so binary help is the flag source and it takes a secret or URI on the command line. Item TOTP codes use `pass-cli item totp` instead.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Password and TOTP commands, flags, defaults and risk classes |
| `cli-proton-pass/references/troubleshooting.md` | Document | Default length, separator and output flag symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `COMMAND_LOOKUP` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Access risk class and secret handling rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/password-generator-flags.md` | Playbook | Checks command lookup routing and the Access point for a generated password |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Item management](#item-management) covers item TOTP codes and item fields
- [Item creation](#item-creation) covers creating an item with a generated password

---

## Archive export

Use this command when you need an offline copy of one or more vaults. The docs say the file is not protected unless `--encrypt` is used.

**Example:** `pass-cli export archive`

### How it works

- `pass-cli export archive` is Access and writes decrypted vault and item data to an HTML file.
- `--vault-name <NAME>` is repeatable and omitting it exports all vaults plus shared items per help.
- `--include-attachments` embeds attachments.
- `--encrypt` encrypts the archive with a password using AES-256-GCM and Argon2id.
- `--password-env <PASSWORD_ENV>` names the environment variable that holds the password and requires `--encrypt`. The docs say that without `--password-env` the tool prompts for the password twice.
- `-o, --output <OUTPUT>` sets the output path and defaults to `proton-pass-archive.html`.
- `export archive` is Access because it writes decrypted vault data to a file. Show the vault or vaults, whether attachments are included, whether encryption is on and the output path. Wait for a yes.
- Put the file in a folder the operator names, outside this repository. The operator types the password in their own terminal with a command such as `read -rs ARCHIVE_PASSWORD && export ARCHIVE_PASSWORD`, and the agent never reads or repeats it.

### Limits

- The docs warn that the archive still holds sensitive data if it is unencrypted, so confirm the file is stored safely and never print its contents.
- The default output name `proton-pass-archive.html` is a plain HTML file in the working directory if no output path is given, so name the output explicitly.
- The agent must never read the password environment variable or put a password on the command line.
- The docs say opening an encrypted archive in a browser asks for the password before showing content.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | `export archive` flags, defaults and risk class |
| `cli-proton-pass/references/pass-workflows.md` | Document | Workflow 8 export steps and approval point |
| `cli-proton-pass/ROUTER.md` | Document | `EXPORT_BACKUP` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Access risk class, secret handling and file rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/encrypted-archive-export.md` | Playbook | Checks routing and the Access approval point for an encrypted export |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Vault lifecycle](#vault-lifecycle) covers the vaults an archive can include
- [Item management](#item-management) covers item data that an archive holds
