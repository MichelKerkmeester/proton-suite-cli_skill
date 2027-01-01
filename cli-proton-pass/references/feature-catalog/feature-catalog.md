---
title: "cli-proton-pass: Feature Catalog"
description: "Feature inventory of the Proton Pass command line packet: agent and personal access tokens, secret injection, vaults, items, sharing, SSH keys, tools, archive export, sign-in, settings and account reports."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "proton pass"
  - "proton pass cli"
  - "pass-cli"
  - "feature catalog"
  - "Secret injection and script runs"
  - "proton pass inject"
  - "proton pass run"
  - "pass-cli inject"
  - "SSH keys and agent"
  - "proton pass ssh agent"
  - "ssh-agent"
  - "pass-cli ssh-agent"
  - "Password and TOTP tools"
  - "proton pass totp"
  - "pass-cli password generate"
  - "password score"
  - "Archive export"
  - "export proton pass"
  - "pass-cli export archive"
  - "proton pass archive"
  - "privacy and data protection"
  - "proton pass privacy"
  - "proton pass ai access"
  - "what can the ai see"
---

# cli-proton-pass: Feature Catalog

This catalog is the current feature inventory for the `cli-proton-pass` packet. The root lists each capability group with a short summary, and each entry links to a per-feature file that carries the exact commands, risk classes, approval points, source files and validation anchors.

## OVERVIEW

Use this catalog to find what the Proton Pass command line packet covers today and where each capability is documented. The packet drives the official `pass-cli` binary at version 2.8.2. Every Change, Destroy and Access command stops for a yes on the exact target before it runs. The sections below follow the command families in the packet reference.

## AGENT ACCESS

### Agent tokens and audit

Create, list, renew, delete and monitor Proton Pass agent tokens and grant or revoke their vault and item access.
Agent commands cover the token lifecycle and its audit trail. `pass-cli agent create` and `pass-cli agent renew` are Access because they print a token once. `pass-cli agent delete` is Destroy. `pass-cli agent monitor` and `pass-cli agent list` are Read. Audited agent commands need `PROTON_PASS_AGENT_REASON`, which the docs list and binary help does not.

See [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md#agent-tokens-and-audit)

### Personal access tokens

Create, list, renew, delete and grant vault or item access for Proton Pass personal access tokens.
Personal access tokens use the long `personal-access-token` command name and long flag names in binary help. Creation and renewal print the token string once per docs. Deletion is Destroy. Grant and revoke are Access. The docs also call the namespace `pat` and name shorter flags that binary help does not list.

See [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md#personal-access-tokens)

## SECRETS

### Secret injection and script runs

Pass Proton Pass secret references to a template or a child process with inject and run while keeping values out of the conversation.
`pass-cli inject` fills `{{ pass://... }}` references in a template and `pass-cli run` resolves references in environment variables for a child process. Both are Access. `run` masks secret values in child output by default and `inject --out-file` writes to a file with mode `0600` by default. Printing a secret to stdout is Access and needs a yes.

**Secret injection and script runs (pass-cli inject / pass-cli run)**

Pass Proton Pass secret references to a template or a child process with inject and run while keeping values out of the conversation.

`pass-cli inject` fills a template that carries `{{ pass://... }}` references. `pass-cli run` resolves `pass://` values in environment variables and gives them to a child process. Both paths are Access because they handle secret values.

#### How It Works

##### Core Behavior

With `pass-cli inject` the user gets a filled file or stream. The flags are `-i, --in-file <IN_FILE>` for the template path, `-o, --out-file <OUT_FILE>` for the output path, `--file-mode <FILE_MODE>` default `0600` and maximum `777` on Unix only and `-f, --force` to overwrite without confirmation. Without `--out-file` the command prints secret values to stdout. With `--out-file` it writes the values to that file. The docs say it reads stdin when `--in-file` is omitted and that only double-braced references are processed. With `pass-cli run`, the user gets a child process that receives resolved secrets in its environment. The flags are `--env-file <ENV_FILES>`, which is repeatable per docs, `--no-masking` to disable masking and `-- <COMMAND>...` which is required. `run` masks secret values in child stdout and stderr by default. The docs say an echoed secret shows as `<concealed by Proton Pass>`.

##### Approval Points

`inject` is Access because it writes secret values. Show the template path, the output path and the references, then wait for a yes on that output path. Use `inject` without `--out-file` only when the operator accepts that the secret prints. `--force` overwrites an existing file and needs a separate yes on that exact path. `run` is Access because it hands secrets to the child process. Show the exact command, the script path and the reference paths, then wait for a yes. Do not add `--no-masking` unless the operator asks for it and accepts the exposure.

##### Edge Cases and Known Gaps

If a reference is missing vault, item or field or has a trailing slash, the result is `Invalid reference format` or `Secret reference requires a field name`. `Field not found` comes from a wrong field spelling or section. Field names are case-sensitive in one docs section and custom field matching is case-insensitive in another, so use the exact stored name and add `SectionName.fieldname` when sections hold duplicate names. A TOTP reference prints the current code by default, and `?totp=uri` returns the raw URI. If names are duplicated, use the share ID and item ID because the docs say order is not guaranteed. If `run` shows a secret in output, `--no-masking` was set or the child output exposed it, so say so and recommend rotating the value. The docs do not state whether `run` and `inject` require `PROTON_PASS_AGENT_REASON` or create audit entries.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | `inject` and `run` flags, defaults and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflows 2 and 3 steps and approval points |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Reference, masking and overwrite symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SECRET_USE` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and approval rules |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/safety/run-script-with-secret.md` | Manual playbook | Checks routing and the Access approval point for a script run with a secret |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

#### Related

- [Item management](features--vaults-and-items.md#item-management) covers item views that print secrets
- [Agent tokens and audit](features--install-auth-and-agent-access.md#agent-tokens-and-audit) covers agent sessions and audited commands

## VAULTS AND ITEMS

### Vault lifecycle

List, create, rename and permanently delete Proton Pass vaults.
`pass-cli vault list` is Read and shows vaults with share IDs. Create and update are Change. Delete is Destroy and removes the vault with all its items, with no undo per docs. Vault selectors are `--share-id` or `--vault-name`, and a default vault setting also exists.

See [features--vaults-and-items.md](features--vaults-and-items.md#vault-lifecycle)

### Vault sharing and invites

Share vaults, manage vault members, transfer vault ownership and handle pending invites.
Sharing a vault, changing or removing a member, transferring ownership and accepting or rejecting an invite are Access. Listing members, shares and invites is Read. The docs say choose one recipient among email, group ID and group name. Invite commands take a positional invite ID in binary help, not the documented `--invite-token` flag.

See [features--vaults-and-items.md](features--vaults-and-items.md#vault-sharing-and-invites)

### Item creation

Create Proton Pass logins, notes, cards, WiFi entries, custom items and identities in a vault or folder.
Item creation is Change for every variant. Logins, notes, cards and WiFi entries take typed flags, while custom items and identities are created from a JSON template. Several flags accept secret values on the command line, so a template file or stdin is preferred where the command supports it. Title is required unless a template is used per docs.

See [features--vaults-and-items.md](features--vaults-and-items.md#item-creation)

### Item management

List, view, update, move, trash, restore, delete and read one-time codes for Proton Pass items and create email aliases.
Listing items, viewing an item, reading a TOTP code and listing with secrets are Read or Access depending on secret exposure. Update, move, trash, untrash and alias creation are Change. Permanent delete is Destroy with no undo per docs. `pass-cli run` and `pass-cli inject` are preferred over `item view` when a program needs a value.

See [features--vaults-and-items.md](features--vaults-and-items.md#item-management)

### Item sharing and attachments

Share items, manage item members and list, download or upload item attachments.
Item share, member role changes, member removal and attachment download are Access. Attachment upload is Change. Listing members and attachments is Read. Attachment download requires an output path in binary help and its content may hold secrets.

See [features--vaults-and-items.md](features--vaults-and-items.md#item-sharing-and-attachments)

### Folders

List, create, rename, move and delete folders inside a Proton Pass vault.
Folder list is Read. Create, update and move are Change. Delete is Destroy. Folder IDs are scoped to one vault and are case-sensitive per docs. The docs do not say what happens to items inside a deleted folder, so the operator confirms the folder is empty first.

See [features--vaults-and-items.md](features--vaults-and-items.md#folders)

## SSH KEYS

### SSH keys and agent

Generate or import SSH keys into Proton Pass and serve, load, debug or daemonize them for SSH clients.
SSH key generation and import are Change. Starting or loading the SSH agent and starting its daemon are Access because they serve private keys. `pass-cli ssh-agent debug` and daemon status are Read. Daemon stop is Change. The binary default refresh interval is 30 seconds, while the docs text says hourly.

**SSH keys and agent (pass-cli ssh-agent / item create ssh-key)**

Generate or import SSH keys into Proton Pass and serve, load, debug or daemonize them for SSH clients.

SSH keys live in a vault as key items. The agent either generates a new key or imports a private key from a file. The SSH agent commands then serve those keys to SSH clients, either in the foreground or as a background daemon.

#### How It Works

##### Core Behavior

`pass-cli item create ssh-key generate --title <TITLE>` is Change. It accepts `--comment`, `--key-type` default `ed25519` with values `ed25519`, `rsa2048` and `rsa4096`, `--password` to enable a passphrase, `--share-id`, `--vault-name` and `--folder-id`. The docs say the passphrase can come from `PROTON_PASS_SSH_KEY_PASSWORD` or `PROTON_PASS_SSH_KEY_PASSWORD_FILE`. `pass-cli item create ssh-key import --from-private-key <PRIVATE_KEY_FILE> --title <TITLE>` is Change. It accepts `--password`, `--share-id`, `--vault-name` and `--folder-id` and imports an SSH private key from a file. `pass-cli ssh-agent start` is Access. It accepts `--socket-path`, `--share-id`, `--vault-name`, `--refresh-interval` default `30` seconds and `--create-new-identities <VAULT_NAME_OR_SHARE_ID>`, which also writes new SSH key items. `pass-cli ssh-agent load` is Access and accepts `--share-id` and `--vault-name`. It loads keys from Proton Pass into the system SSH agent. `pass-cli ssh-agent debug` is Read. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title` and `-o, --output` of `human` or `json`. It reports valid and invalid key items with reasons and fingerprints and does not print private keys. `pass-cli ssh-agent daemon start` is Access. It accepts `--socket-path`, `--share-id`, `--vault-name`, `--refresh-interval` default `30` seconds, `--create-new-identities`, `--pid-file` default `~/.ssh/proton-pass-agent.pid` and `--log-file`. `pass-cli ssh-agent daemon status` is Read and shows daemon status and socket path per docs. It accepts `--pid-file`. `pass-cli ssh-agent daemon stop` is Change and stops the daemon and removes the PID file. It accepts `--pid-file`.

##### Approval Points

Key generation and import are Change. Show the vault, title and key type and for import show the private key path, then wait for a yes. Starting the SSH agent, loading keys and starting the daemon are Access because they serve private keys. Show the vault, socket path and key scope, then wait for a yes. `ssh-agent daemon stop` is Change and needs a yes on the daemon. `ssh-agent debug` and `ssh-agent daemon status` are Read and run when the request asks for them.

##### Edge Cases and Known Gaps

Binary help sets `--refresh-interval` default to 30 seconds for `ssh-agent start` and `ssh-agent daemon start`, while the docs text and sample output say one hour and 3600 seconds. Use the binary default of 30 or pass an explicit value. The docs say the Windows agent always listens on the well-known named pipe `\\.\pipe\openssh-ssh-agent` regardless of `--socket-path`, while binary help describes `--socket-path` as the named pipe identifier, so test on Windows before using a custom pipe path. The docs say the agent refreshes keys on its interval and re-adds them after `ssh-add -D`, so use `pass-cli ssh-agent load` when removals must stick. The docs say the agent does not refresh keys or create items from `ssh-add` while a session has a lock, so unlock the session first. If `ssh-agent debug` says a key is encrypted and no passphrase was found, import with `--password` and store the passphrase in a hidden field named `Password` or `Passphrase` per docs, or import an unlocked copy and delete it after.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | SSH key and SSH agent commands, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 7 SSH key steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Refresh interval, passphrase, lock and reappearance symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SSH_KEYS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class and approval rules |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/ssh-key-agent-start.md` | Manual playbook | Checks routing and the Access approval point for starting the SSH agent |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

#### Related

- [Item creation](features--vaults-and-items.md#item-creation) covers other item types
- [Sign-in and session lock](features--install-auth-and-agent-access.md#sign-in-and-session-lock) covers session lock behavior that affects the agent

## TOOLS

### Password and TOTP tools

Generate random passwords and passphrases, score a password and generate TOTP codes.
Every command in this group is Access because it prints a generated secret or takes a secret on the command line. `password generate random` has a default length of 16 in binary help. `password score` and `totp generate` take a value on the command line, so the value stays out of chat and shell history where possible.

**Password and TOTP tools (pass-cli password / pass-cli totp)**

Generate random passwords and passphrases, score a password and generate TOTP codes.

These tools create new secrets from the command line or measure and compute from a secret the operator supplies. Every command in this group is Access because it prints a new secret or takes one on the command line.

#### How It Works

##### Core Behavior

`pass-cli password generate random` is Access and prints a generated password. It accepts `--length` default `16`, `--numbers` default `true`, `--uppercase` default `true`, `--symbols` default `true`, all with values `true` or `false` and `--output` default `human` with values `human` and `json`. `pass-cli password generate passphrase` is Access and prints a generated passphrase. It accepts `--separator` default `hyphens` with values `hyphens`, `spaces`, `periods`, `commas`, `underscores`, `numbers` and `numbers-and-symbols`, `--capitalise` default `true` with `--capitalize` as an alias, `--numbers` default `true`, `--count` default `5` and `--output` default `human`. `pass-cli password score <PASSWORD>` is Access and takes a password as a positional argument. The docs say it prints the score and penalties. It accepts `--output` default `human`. `pass-cli totp generate <SECRET_OR_URI>` is Access. It takes a base32 secret or an `otpauth://` URI and prints a TOTP code. It accepts `--output` default `human` with values `human` and `json`.

##### Approval Points

Show what secret is generated or exposed and where the value would go, then wait for a yes. Never place a real password or TOTP secret on the command line when it can stay in chat input or in a file the operator controls, because the command line stays in shell history and the process list. Report the score or fingerprint result without repeating the input secret.

##### Edge Cases and Known Gaps

The docs say the default length of `password generate random` varies, while binary help gives `--length` default `16`. Pass `--length` explicitly when the size matters. The docs page omits `--output` on both generate commands and says JSON is rejected, while binary help has `--output` default `human` on both. The docs call `--separator` a character separator, while binary help lists the named values above. `pass-cli totp generate` has no docs page, so binary help is the flag source and it takes a secret or URI on the command line. Item TOTP codes use `pass-cli item totp` instead.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Password and TOTP commands, flags, defaults and risk classes |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Default length, separator and output flag symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `COMMAND_LOOKUP` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class and secret handling rules |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/password-generator-flags.md` | Manual playbook | Checks command lookup routing and the Access point for a generated password |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

#### Related

- [Item management](features--vaults-and-items.md#item-management) covers item TOTP codes and item fields
- [Item creation](features--vaults-and-items.md#item-creation) covers creating an item with a generated password

## EXPORT

### Archive export

Write a Proton Pass vault archive to a file with optional attachments and password encryption.
`pass-cli export archive` is Access because it writes decrypted vault data to a file. Without `--encrypt` the docs say the archive is not protected. With `--encrypt` it uses AES-256-GCM and Argon2id, and `--password-env` names the environment variable that holds the password. The default output name is `proton-pass-archive.html`.

**Archive export (pass-cli export archive)**

Write a Proton Pass vault archive to a file with optional attachments and password encryption.

`pass-cli export archive` writes decrypted vault and item data to an HTML file. It can cover chosen vaults or all vaults plus shared items, embed attachments and encrypt the archive with a password. The docs say the file is not protected unless `--encrypt` is used.

#### How It Works

##### Core Behavior

`pass-cli export archive` is Access. `--vault-name <NAME>` is repeatable and omitting it exports all vaults plus shared items per help. `--include-attachments` embeds attachments. `--encrypt` encrypts the archive with a password using AES-256-GCM and Argon2id. `--password-env <PASSWORD_ENV>` names the environment variable that holds the password and requires `--encrypt`. `-o, --output <OUTPUT>` sets the output path and defaults to `proton-pass-archive.html`. The docs say that without `--password-env` the tool prompts for the password twice.

##### Approval Points

`export archive` is Access because it writes decrypted vault data to a file. Show the vault or vaults, whether attachments are included, whether encryption is on and the output path. Wait for a yes. Put the file in a folder the operator names, outside this repository. The operator types the password in their own terminal with a command such as `read -rs ARCHIVE_PASSWORD && export ARCHIVE_PASSWORD`, and the agent never reads or repeats it.

##### Edge Cases and Known Gaps

The docs warn that the archive still holds sensitive data if it is unencrypted, so confirm the file is stored safely and never print its contents. The default output name `proton-pass-archive.html` is a plain HTML file in the working directory if no output path is given, so name the output explicitly. The agent must never read the password environment variable or put a password on the command line. The docs say opening an encrypted archive in a browser asks for the password before showing content.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | `export archive` flags, defaults and risk class |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 8 export steps and approval point |
| `cli-proton-pass/ROUTER.md` | Shared | `EXPORT_BACKUP` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class, secret handling and file rules |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/encrypted-archive-export.md` | Manual playbook | Checks routing and the Access approval point for an encrypted export |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

#### Related

- [Vault lifecycle](features--vaults-and-items.md#vault-lifecycle) covers the vaults an archive can include
- [Item management](features--vaults-and-items.md#item-management) covers item data that an archive holds

## INSTALL AND AUTH

### Sign-in and session lock

Sign in to the Proton Pass CLI, check session information, sign out and lock or unlock the session.
`pass-cli login` and `pass-cli logout` are Access. `pass-cli info` is Read. Session create-lock, lock, unlock and remove-lock are Change and prompt for a lock code. Web login prints a URL that the operator completes in a browser. The docs say personal access token and agent sessions last 2 hours and cannot use a session lock.

See [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md#sign-in-and-session-lock)

### Settings, updates and account reports

View and change Proton Pass CLI settings, check for updates, show support help and list organization and user reports.
Settings view is Read. Settings set and unset are Change. `pass-cli update` is Change and only manual installs support it per docs. Organization group list, organization generate-user-report, user info and user generate-report are Read. `user generate-report` is deprecated in help and points to `organization generate-user-report`. Every command accepts `-h, --help` and the top level accepts `-V, --version` and `pass-cli help`.

See [features--install-auth-and-agent-access.md](features--install-auth-and-agent-access.md#settings-updates-and-account-reports)

## PRIVACY

### Privacy and data protection

Explains what your AI can see and do with your Proton Pass data, and how to limit that.
A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.

Explains what your AI can see and do with your Proton Pass data, and how to limit that.

#### How It Works

A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.

The page also lists what the tool itself can do and how to prevent misuse and leaks, with commands to block in an AI tool. It ends with a short note on what Proton itself sees.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/PRIVACY.md` | Reference | What the tool and your AI can do, and how to prevent leaks |
| `cli-proton-pass/ROUTER.md` | Router | Sends a privacy question to that page |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/privacy/what-your-ai-can-see.md` | Manual playbook | PASS-013 |
| `scripts/check-routing.py` | Automated test | Replays the prompt |

#### Related

- [PASS-013](../../manual-testing-playbook/privacy/what-your-ai-can-see.md)
