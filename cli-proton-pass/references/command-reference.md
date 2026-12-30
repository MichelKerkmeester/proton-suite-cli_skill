---
title: Proton Pass Command Reference
description: Every command and flag in pass-cli 2.8.2 help with its risk class, grouped by command family.
trigger_phrases:
  - "pass-cli flags"
  - "proton pass command"
  - "proton pass cli options"
  - "pass-cli agent command"
  - "proton pass totp"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Pass Command Reference

Check an option or subcommand here before you run `pass-cli`. The binary help of version 2.8.2 is the authority for every command and flag.

---

## 1. OVERVIEW

### Purpose

Lists every command and flag from `pass-cli` 2.8.2 help, grouped by command family. Each command row carries a risk class from [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md). Secret-printing commands and secret-printing flags are marked in the Notes column.

### When to Use

- You need the exact spelling of a subcommand or flag.
- You need the allowed values or default of a flag.
- You need the risk class of a command before you ask for approval.
- You need to check which commands print a secret or token.

### Boundaries

- **In scope**: commands, subcommands, positional arguments, flags, allowed values, defaults and risk classes from binary help 2.8.2.
- **Out of scope**: install steps and sign-in details belong in [install-and-auth.md](./install-and-auth.md). End-to-end tasks belong in [pass-workflows.md](./pass-workflows.md). Documentation differences belong in [troubleshooting.md](./troubleshooting.md).

### Key Sources

- `pass-cli --help` 2.8.2: every command, flag, value list and default.
- The version listing, [versions.json](https://proton.me/download/pass-cli/versions.json): version 2.8.2 download names and hashes.
- The Proton Pass CLI documentation: documented behavior, examples and warnings where binary help gives none.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): risk class definitions.

---

## 2. GLOBAL CONVENTIONS AND RISK CLASSES

The binary name is `pass-cli`. Every command and subcommand accepts `-h, --help`. The top level also accepts `-V, --version`. The top-level `help` command prints this message or the help of a subcommand.

| Class | Definition from the shared safety reference |
|---|---|
| Read | Lists, status, versions and metadata without secret values. Run it when the request asks. |
| Change | Create, update, upload, rename, move, trash, connect and settings. Show the exact command and target, then wait for a yes. |
| Destroy | Permanent delete, emptying trash, removing a vault or an overwrite of the only copy. Show what is lost, then wait for a yes on that exact target. |
| Access | Invites, public links, roles, tokens, ownership transfer and secret exposure. Show who gets what or what secret is exposed, then wait for a yes. |

### Commands and Flags That Print or Expose Secrets

| Command or flag | Risk class | Why |
|---|---|---|
| `item view` | Access | Prints the item fields, including secret fields. |
| `item list --show-secrets` | Access | Prints full item content in JSON. Requires `--output json` and is not allowed with agent sessions. |
| `item totp` | Access | Prints a TOTP code for the item. |
| `inject` to stdout | Access | Prints the filled template, including secret values. |
| `inject --out-file` | Access | Writes secret values into the output file. |
| `export archive` | Access | Writes decrypted vault and item data to an HTML file. Use `--encrypt` for password protection. |
| `run` | Access | Passes resolved secrets to the child process. Masks them in child stdout and stderr by default. |
| `totp generate <SECRET_OR_URI>` | Access | Takes a secret or URI on the command line and prints a code. |
| `password generate random` and `password generate passphrase` | Access | Prints a generated password or passphrase. |
| `password score <PASSWORD>` | Access | Takes a password on the command line. Prints only the score and penalties. |
| `login --pat <PAT>` | Access | Puts the token on the command line. Prefer the environment variable from the docs. |
| `agent create` and `agent renew` | Access | The docs say the token appears once at creation or renewal. |
| `personal-access-token create` and `personal-access-token renew` | Access | The docs say the token string is printed at creation or renewal. |
| `item create login --password`, `item create wifi --password`, `item create credit-card --number/--cvv/--pin`, `item update --field` | Change | These flags accept secret values on the command line. Use a restricted template file or stdin where the command supports it. |

Secret values on a command line stay in shell history and the process list. Never ask the operator to paste a secret into the conversation.

---

## 3. AGENT

Agents are personal access tokens with audit logging. The docs say agent sessions last 2 hours and cannot have a session lock. Create output is always JSON per the docs and contains the token string. The token is shown only once.

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli agent create <NAME>` | `--expiration <EXPIRATION>` required. Values: `1h`, `1d`, `1w`, `1m`, `3m`, `6m`, `1y`. `--vault <VAULTS>` repeatable. | Access | Prints the token once. The operator stores it. Default vault access is none until a grant is made. |
| `pass-cli agent list` | `--output <OUTPUT>` values: `human`, `json`. | Read | Lists agents with IDs and expiration dates per docs. |
| `pass-cli agent delete <NAME>` | Positional `<NAME>`. | Destroy | Permanently deletes the agent. Its token stops working. |
| `pass-cli agent monitor [NAME]` | Positional `[NAME]` optional. `--limit <LIMIT>` default `100`. `--output <OUTPUT>` values: `human`, `json`. | Read | Lists audit entries. `NAME` is required when logged in as a user account. |
| `pass-cli agent access grant <NAME>` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--role <ROLE>` default `viewer`, values: `viewer`, `editor`, `manager`. | Access | Grants vault or item access. The docs say choose one vault selector. Default role is `viewer`. |
| `pass-cli agent access revoke <NAME>` | `--share-id <SHARE_ID>` required in usage. | Access | Revokes vault access from the agent. |
| `pass-cli agent renew <NAME>` | `--expiration <EXPIRATION>` required. Values: `1h`, `1d`, `1w`, `1m`, `3m`, `6m`, `1y`. `--output <OUTPUT>` values: `human`, `json`. | Access | Issues a new token. The old token stops working. Grants are kept per docs. |
| `pass-cli agent instructions` | No flags. | Read | Prints agent usage instructions as Markdown. |

The docs list these commands as requiring `PROTON_PASS_AGENT_REASON` in an agent session: `item view`, `item create` (any variant), `item update`, `item trash`, `item untrash`, `item move` and `vault update`. The value must be non-empty and at most 300 characters. Binary help does not list the environment variable.

---

## 4. LOGIN, LOGOUT AND INFO

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli login` | `--pat <PAT>` with format `pst_<token>::<key>`. | Access | Without `--pat` it uses web login per help. The operator completes the browser flow. The docs also document `PROTON_PASS_PERSONAL_ACCESS_TOKEN`. Docs flag `--personal-access-token` is not in binary help. |
| `pass-cli logout` | `--force`. | Access | Ends the session and removes local session data. `--force` continues local cleanup if remote logout fails. |
| `pass-cli info` | `-o, --output <OUTPUT>` values: `human`, `json`. | Read | Shows session information. Output includes account fields per docs. |

---

## 5. INJECT AND RUN

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli inject` | `--file-mode <FILE_MODE>` default `0600`, maximum `777`, Unix only, ignored without `--out-file`. `-f, --force` overwrite without confirmation. `-i, --in-file <IN_FILE>` template path. `-o, --out-file <OUT_FILE>` output path. | Access | Reads a template and replaces `{{ pass://... }}` references. Without `--out-file` it prints secrets to stdout. With `--out-file` it writes secrets to that file. Reads stdin when `--in-file` is omitted per docs. |
| `pass-cli run` | `--env-file <ENV_FILES>` Dotenv file, repeatable per docs. `--no-masking` disables masking of secrets on stdout and stderr. `-- <COMMAND>...` required command and arguments. | Access | Resolves `pass://` values in environment variables and passes them to the child process. Masks secret values in output by default. |

---

## 6. VAULT

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli vault list` | `--output <OUTPUT>` values: `human`, `json`. | Read | Lists vaults with share IDs. |
| `pass-cli vault create` | `--name <NAME>` required. | Change | Creates a vault. |
| `pass-cli vault update` | `--name <NAME>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Change | Renames a vault. Docs require one vault selector. |
| `pass-cli vault delete` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Destroy | Deletes the vault and all items in it. No undo per docs. Docs require one vault selector. |
| `pass-cli vault member list` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Lists vault members. |
| `pass-cli vault member update` | `--member-share-id <MEMBER_SHARE_ID>` required. `--role <ROLE>` required, values: `viewer`, `editor`, `manager`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Access | Changes a member role. |
| `pass-cli vault member remove` | `--member-share-id <MEMBER_SHARE_ID>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Access | Removes a member from the vault. |
| `pass-cli vault share` | Positional `[EMAIL]`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--group-id <GROUP_ID>`. `--group-name <GROUP_NAME>`. `--role <ROLE>` default `viewer`, values: `viewer`, `editor`, `manager`. | Access | Shares a vault. Docs say choose one of email, group ID or group name. |
| `pass-cli vault transfer` | Positional `<MEMBER_SHARE_ID>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Access | Transfers vault ownership to that member. Docs require one vault selector. |

---

## 7. ITEM

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli item list [VAULT_NAME]` | Positional `[VAULT_NAME]`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--filter-type <FILTER_TYPE>` values: `note`, `login`, `alias`, `credit-card`, `identity`, `ssh-key`, `wifi`, `custom`. `--filter-state <FILTER_STATE>` values: `active`, `trashed`. `--sort-by <SORT_BY>` values: `alphabetic-asc`, `alphabetic-desc`, `created-asc`, `created-desc`. `--output <OUTPUT>` values: `human`, `json`. `--show-secrets` includes full content in JSON, requires `--output json`, not allowed with agent sessions. | Read without `--show-secrets`. Access with `--show-secrets`. | Lists items. The docs describe JSON with `items` and `folders` keys. |
| `pass-cli item create login` | `--get-template`. `--from-template <FROM_TEMPLATE>` path or `-` for stdin. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--title <TITLE>`. `--username <USERNAME>`. `--email <EMAIL>`. `--password <PASSWORD>`. `--generate-password[=<SETTINGS>]` settings format `length,uppercase,symbols`. `--generate-passphrase[=<WORD_COUNT>]`. `--url <URL>` repeatable. `--folder-id <FOLDER_ID>`. | Change | Creates a login. `--password` accepts a secret on the command line. Docs say title is required unless using a template. |
| `pass-cli item create note` | `--get-template`. `--from-template <FROM_TEMPLATE>`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--title <TITLE>`. `--note <NOTE>`. `--folder-id <FOLDER_ID>`. | Change | Creates a note. Note content can hold a secret. |
| `pass-cli item create credit-card` | `--get-template`. `--from-template <FROM_TEMPLATE>`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--title <TITLE>`. `--cardholder-name <CARDHOLDER_NAME>`. `--number <NUMBER>`. `--cvv <CVV>`. `--expiration-date <EXPIRATION_DATE>` format `YYYY-MM`. `--pin <PIN>`. `--note <NOTE>`. `--folder-id <FOLDER_ID>`. | Change | Creates a card. Number, CVV and PIN are secrets on the command line. |
| `pass-cli item create wifi` | `--get-template`. `--from-template <FROM_TEMPLATE>`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--title <TITLE>`. `--ssid <SSID>`. `--password <PASSWORD>`. `--security <SECURITY>` help names `wpa`, `wpa2`, `wpa3`, `wep`, `open`, `none`. `--note <NOTE>`. `--folder-id <FOLDER_ID>`. | Change | Creates a WiFi item. `--password` accepts a secret on the command line. |
| `pass-cli item create custom` | `--get-template`. `--from-template <FROM_TEMPLATE>` path or `-` for stdin. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--folder-id <FOLDER_ID>`. | Change | Creates a custom item from a JSON template. |
| `pass-cli item create identity` | `--get-template`. `--from-template <FROM_TEMPLATE>` path or `-` for stdin. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--folder-id <FOLDER_ID>`. | Change | Creates an identity from a JSON template. |
| `pass-cli item create ssh-key generate` | `--title <TITLE>` required. `--comment <COMMENT>`. `--key-type <KEY_TYPE>` default `ed25519`, values: `ed25519`, `rsa2048`, `rsa4096`. `--password` enable a passphrase. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--folder-id <FOLDER_ID>`. | Change | Generates an SSH key. Passphrase can come from `PROTON_PASS_SSH_KEY_PASSWORD` or `PROTON_PASS_SSH_KEY_PASSWORD_FILE` per docs. |
| `pass-cli item create ssh-key import` | `--from-private-key <PRIVATE_KEY_FILE>` required. `--title <TITLE>` required. `--password` enable a passphrase. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--folder-id <FOLDER_ID>`. | Change | Imports an SSH private key from a file. |
| `pass-cli item update` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--field <FIELDS>` format `field_name=field_value`, repeatable. `--field-type <FIELD_TYPE>` default `text`, values: `text`, `hidden`, `totp`. | Change | Updates fields. `--field` accepts secret values on the command line. Docs require at least one `--field`. |
| `pass-cli item view [URI]` | Positional `[URI]` format `pass://SHARE_ID/ITEM_ID[/FIELD]`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--field <FIELD>`. `--output <OUTPUT>` values: `human`, `json`. | Access | Prints item fields and secrets. Prefer `run` or `inject` to keep values out of the conversation. |
| `pass-cli item move` | `--from-share-id <FROM_SHARE_ID>`. `--from-vault-name <FROM_VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--to-share-id <TO_SHARE_ID>`. `--to-vault-name <TO_VAULT_NAME>`. `--to-folder-id <TO_FOLDER_ID>`. `--to-share-root`. | Change | Moves one item to a vault, a folder or the vault root. Docs require exactly one destination. Cross-vault moves return a new item ID per docs. |
| `pass-cli item trash` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. | Change | Moves an item to trash. Reversible with `item untrash`. |
| `pass-cli item untrash` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. | Change | Restores an item from trash. |
| `pass-cli item delete` | `--share-id <SHARE_ID>` required in usage. `--item-id <ITEM_ID>` required in usage. | Destroy | Permanently deletes the item. No undo per docs. |
| `pass-cli item share` | Positional `[EMAIL]`. `--share-id <SHARE_ID>` required. `--item-id <ITEM_ID>` required. `--group-id <GROUP_ID>`. `--group-name <GROUP_NAME>`. `--role <ROLE>` default `viewer`, values: `viewer`, `editor`, `manager`. | Access | Shares an item. Docs say choose one of email, group ID or group name. |
| `pass-cli item member list` | `--share-id <SHARE_ID>` required. `--item-id <ITEM_ID>` required. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Lists item members. |
| `pass-cli item member update` | `--share-id <SHARE_ID>` required. `--member-share-id <MEMBER_SHARE_ID>` required. `--role <ROLE>` required, values: `viewer`, `editor`, `manager`. | Access | Changes an item member role. |
| `pass-cli item member remove` | `--share-id <SHARE_ID>` required. `--member-share-id <MEMBER_SHARE_ID>` required. | Access | Removes an item member. |
| `pass-cli item totp [URI]` | Positional `[URI]` format `pass://SHARE_ID/ITEM_ID[/FIELD]`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--field <FIELD>`. `--output <OUTPUT>` values: `human`, `json`. | Access | Prints TOTP codes. Supports `?totp=code` and `?totp=uri` in references per docs. |
| `pass-cli item attachment list` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--output <OUTPUT>` values: `human`, `json`. | Read | Lists attachments with IDs, names and sizes per docs. |
| `pass-cli item attachment download` | `--share-id <SHARE_ID>` required. `--item-id <ITEM_ID>` required. `--attachment-id <ATTACHMENT_ID>` required. `--output <OUTPUT>` required. | Access | Writes attachment content to the output path. Content may hold secrets. |
| `pass-cli item attachment upload` | `--file <FILE>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--name <NAME>`. `--concurrency <CONCURRENCY>` default `4`. | Change | Uploads a file as an attachment. |
| `pass-cli item alias create` | `--prefix <PREFIX>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Change | Creates an email alias. |

---

## 8. FOLDER

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli folder list` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--parent-id <PARENT_ID>` filter by parent. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Lists folders in a vault. |
| `pass-cli folder create` | `--name <NAME>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--parent-id <PARENT_ID>`. | Change | Creates a folder. Prints the new folder ID per docs. |
| `pass-cli folder update` | `--folder-id <FOLDER_ID>` required. `--name <NAME>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Change | Renames a folder. |
| `pass-cli folder delete` | `--folder-id <FOLDER_ID>` required. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Destroy | Deletes a folder. The docs do not say what happens to items inside it. Confirm the folder is empty first. |
| `pass-cli folder move` | `--folder-id <FOLDER_ID>` required. `--parent-folder-id <PARENT_FOLDER_ID>` new parent, omit to move to root. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Change | Moves a folder to a new parent. |

---

## 9. EXPORT ARCHIVE

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli export archive` | `--vault-name <NAME>` repeatable. Omit to export all vaults plus shared items per help. `--include-attachments` embed attachments. `--encrypt` encrypt archive with a password using AES-256-GCM and Argon2id. `--password-env <PASSWORD_ENV>` environment variable holding the password, requires `--encrypt`. `-o, --output <OUTPUT>` default `proton-pass-archive.html`. | Access | Writes decrypted vault data to the output file. The docs say the file is not protected unless `--encrypt` is used. |

---

## 10. ORGANIZATION AND USER

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli organization group list` | `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Lists organization groups. Binary help says organization admins only. |
| `pass-cli organization generate-user-report` | `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Generates an organization member report. Reports include member emails and metrics per docs. |
| `pass-cli user info` | `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Shows user account information. |
| `pass-cli user generate-report` | `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Deprecated in help. Use `organization generate-user-report`. |

---

## 11. INVITE

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli invite list` | `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Lists pending invites. The changelog says JSON output prints the invite token. |
| `pass-cli invite accept <INVITE_ID>` | Positional `<INVITE_ID>` required. | Access | Accepts an invite. Binary help takes a plain ID, not the docs flag `--invite-token`. |
| `pass-cli invite reject <INVITE_ID>` | Positional `<INVITE_ID>` required. | Access | Rejects an invite. Binary help takes a plain ID, not the docs flag `--invite-token`. |

---

## 12. PASSWORD AND TOTP

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli password generate random` | `--length <LENGTH>` default `16`. `--numbers <NUMBERS>` default `true`, values: `true`, `false`. `--uppercase <UPPERCASE_LETTERS>` default `true`, values: `true`, `false`. `--symbols <SYMBOLS>` default `true`, values: `true`, `false`. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Access | Prints a generated password. |
| `pass-cli password generate passphrase` | `--separator <SEPARATOR>` default `hyphens`, values: `hyphens`, `spaces`, `periods`, `commas`, `underscores`, `numbers`, `numbers-and-symbols`. `--capitalise <CAPITALISE>` default `true`, alias `--capitalize`, values: `true`, `false`. `--numbers <INCLUDE_NUMBERS>` default `true`, values: `true`, `false`. `--count <COUNT>` default `5`. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Access | Prints a generated passphrase. |
| `pass-cli password score <PASSWORD>` | Positional `<PASSWORD>` required. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Access | Takes a password on the command line. Prints the score and penalties per docs. |
| `pass-cli totp generate <SECRET_OR_URI>` | Positional `<SECRET_OR_URI>` required, base32 secret or `otpauth://` URI. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Access | Takes a secret or URI on the command line and prints a TOTP code. |

---

## 13. PERSONAL ACCESS TOKEN

The docs also call this namespace `pat`. Binary help 2.8.2 lists only `personal-access-token` and only the long flag names below. The docs name `--pat-id` and `--pat-name` aliases that binary help does not list.

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli personal-access-token create` | `--name <NAME>` required. `--expiration <EXPIRATION>` required, values: `1h`, `1d`, `1w`, `1m`, `3m`, `6m`, `1y`. `--output <OUTPUT>` values: `human`, `json`. | Access | Prints the token string once per docs. The operator stores it. |
| `pass-cli personal-access-token list` | `--output <OUTPUT>` values: `human`, `json`. | Read | Lists tokens with IDs and expiration dates per docs. |
| `pass-cli personal-access-token delete` | `--personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>` required. | Destroy | Permanently deletes the token. Any session using it loses access. |
| `pass-cli personal-access-token renew` | `--expiration <EXPIRATION>` required, values: `1h`, `1d`, `1w`, `1m`, `3m`, `6m`, `1y`. `--personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>`. `--personal-access-token-name <PERSONAL_ACCESS_TOKEN_NAME>`. `--output <OUTPUT>` values: `human`, `json`. | Access | Issues a new token string. The old token stops working per docs. Docs require one ID or name. |
| `pass-cli personal-access-token access grant` | `--personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>`. `--personal-access-token-name <PERSONAL_ACCESS_TOKEN_NAME>`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `--role <ROLE>` default `viewer`, values: `viewer`, `editor`, `manager`. | Access | Grants vault or item access. Docs require one token selector and one vault selector. Default role is `viewer`. |
| `pass-cli personal-access-token access revoke` | `--share-id <SHARE_ID>` required. `--personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>`. `--personal-access-token-name <PERSONAL_ACCESS_TOKEN_NAME>`. | Access | Revokes vault access from the token. Docs require one token selector. |
| `pass-cli personal-access-token access list-access` | `--personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>`. `--personal-access-token-name <PERSONAL_ACCESS_TOKEN_NAME>`. `--output <OUTPUT>` values: `human`, `json`. | Read | Lists token access grants with role and expiry per docs. |

---

## 14. SHARE

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli share list` | `--only-items <ONLY_ITEMS>` default `false`, values: `true`, `false`. `--only-vaults <ONLY_VAULTS>` default `false`, values: `true`, `false`. `--output <OUTPUT>` default `human`, values: `human`, `json`. | Read | Lists shares. The docs omit `--only-items` and `--only-vaults`. |

---

## 15. SESSION

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli session create-lock` | `--idle-timeout <IDLE_TIMEOUT>` default `300`, minimum `30`, maximum `900` seconds. | Change | Creates a session lock with a lock code typed at the prompt. Docs say PAT and agent sessions cannot use a lock. |
| `pass-cli session lock` | No flags. | Change | Locks the session now. Requires an existing lock. |
| `pass-cli session unlock` | No flags. | Change | Unlocks with the lock code typed at the prompt. |
| `pass-cli session remove-lock` | No flags. | Change | Removes the session lock. Prompts for the current lock code. |

---

## 16. SSH AGENT

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli ssh-agent start` | `--socket-path <SOCKET_PATH>` socket on Unix or named pipe identifier on Windows. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--refresh-interval <REFRESH_INTERVAL>` default `30` seconds. `--create-new-identities <VAULT_NAME_OR_SHARE_ID>` vault name or share ID. | Access | Starts a Proton Pass SSH agent and serves keys. `--create-new-identities` also writes new SSH key items. |
| `pass-cli ssh-agent load` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. | Access | Loads SSH keys from Proton Pass into the system SSH agent. |
| `pass-cli ssh-agent debug` | `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--item-id <ITEM_ID>`. `--item-title <ITEM_TITLE>`. `-o, --output <OUTPUT>` values: `human`, `json`. | Read | Reports valid and invalid SSH key items with reasons and fingerprints. Does not print private keys. |
| `pass-cli ssh-agent daemon start` | `--socket-path <SOCKET_PATH>`. `--share-id <SHARE_ID>`. `--vault-name <VAULT_NAME>`. `--refresh-interval <REFRESH_INTERVAL>` default `30` seconds. `--create-new-identities <VAULT_NAME_OR_SHARE_ID>`. `--pid-file <PID_FILE>` default `~/.ssh/proton-pass-agent.pid`. `--log-file <LOG_FILE>` capture daemon output. | Access | Starts the SSH agent as a background daemon. `--create-new-identities` also writes new SSH key items. |
| `pass-cli ssh-agent daemon status` | `--pid-file <PID_FILE>` default `~/.ssh/proton-pass-agent.pid`. | Read | Shows daemon status and socket path per docs. |
| `pass-cli ssh-agent daemon stop` | `--pid-file <PID_FILE>` default `~/.ssh/proton-pass-agent.pid`. | Change | Stops the daemon and removes the PID file. |

---

## 17. SETTINGS

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli settings view` | No flags. | Read | Shows current settings. |
| `pass-cli settings set default-vault` | `--vault-name <VAULT_NAME>`. `--share-id <SHARE_ID>`. | Change | Sets the default vault. Docs require one selector. |
| `pass-cli settings set default-format <FORMAT>` | Positional `<FORMAT>` required, `human` or `json`. | Change | Sets the default output format. |
| `pass-cli settings unset default-vault` | No flags. | Change | Clears the default vault. |
| `pass-cli settings unset default-format` | No flags. | Change | Clears the default output format. |

---

## 18. UPDATE AND SUPPORT

| Command | Arguments and flags | Risk class | Notes |
|---|---|---|---|
| `pass-cli update` | `-y, --yes` skip confirmation. `--set-track <SET_TRACK>` change the release track to check updates, default `stable` in help. Docs name `stable` and `beta`. | Change | Updates the binary. Docs say only manual installs support the update command and track switching. |
| `pass-cli support` | No flags. | Read | Binary help says reach out for help. The docs have no page for this command. |

---

## 19. RELATED RESOURCES

- [`install-and-auth.md`](./install-and-auth.md): install, checksum, sign-in, storage and environment variables.
- [`pass-workflows.md`](./pass-workflows.md): task sequences with approval points and result checks.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes, fixes and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
- [`SKILL.md`](../SKILL.md): packet entry point and rules.
