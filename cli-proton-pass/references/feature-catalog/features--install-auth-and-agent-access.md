---
title: "cli-proton-pass: Install auth and agent access"
description: "Feature catalog for install and auth and agent access."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Sign-in and session lock"
  - "proton pass login"
  - "pass-cli login"
  - "proton pass session lock"
  - "Settings, updates and account reports"
  - "pass-cli settings"
  - "pass-cli update"
  - "proton pass user info"
  - "Agent tokens and audit"
  - "proton pass agent token"
  - "pass-cli agent"
  - "proton pass agent monitor"
  - "Personal access tokens"
  - "proton pass personal access token"
  - "pass-cli personal-access-token"
  - "proton pass pat"
---

# cli-proton-pass: Install auth and agent access

[All features](feature-catalog.md) · [Sign-in and session lock](#sign-in-and-session-lock) · [Settings, updates and account reports](#settings-updates-and-account-reports) · [Agent tokens and audit](#agent-tokens-and-audit) · [Personal access tokens](#personal-access-tokens) · [Secret injection and script runs](#secret-injection-and-script-runs) · [Privacy and data protection](#privacy-and-data-protection)

---

## Sign-in and session lock

Use these commands to sign in through a browser or a token, see the session state, sign out and add a local lock that asks for a lock code. The agent never asks for, types or stores a password, 2FA code, recovery phrase or token.

**Example:** `pass-cli login`

### How it works

#### Sign in and out

- `pass-cli login` is Access. Without `--pat` it uses web login per help and prints a URL. The operator opens the URL and completes the flow in a browser.
- The docs say web login supports SSO, two-factor authentication and hardware security keys.
- For a Proton Pass extra password the docs give three routes: `PROTON_PASS_EXTRA_PASSWORD`, `PROTON_PASS_EXTRA_PASSWORD_FILE` or an interactive prompt, with three attempts before logout.
- `--pat <PAT>` takes a token in the form `pst_<token>::<key>`. The docs also document `PROTON_PASS_PERSONAL_ACCESS_TOKEN` through the environment.
- `pass-cli logout` is Access. It ends the session and removes local session data. `--force` continues local cleanup when remote logout fails. The docs warn that a forced logout leaves the session listed on the account active sessions page.

#### Session info and lock

- `pass-cli info` is Read. It accepts `-o, --output` of `human` or `json` and shows session information, including account fields per docs.
- `pass-cli session create-lock` is Change. It accepts `--idle-timeout` default `300` with minimum `30` and maximum `900` seconds. It creates a session lock with a lock code typed at the prompt.
- `pass-cli session lock` is Change. It locks the session now and requires an existing lock.
- `pass-cli session unlock` is Change. It unlocks with the lock code typed at the prompt.
- `pass-cli session remove-lock` is Change. It removes the session lock and prompts for the current lock code.

#### Approval points

- `login` and `logout` are Access. Show which account or session changes and wait for a yes. The operator runs the browser flow and types every secret at the prompt.
- `session create-lock`, `session lock`, `session unlock` and `session remove-lock` are Change. Show the exact command, the idle timeout for a new lock and that the lock code is typed at the prompt, then wait for a yes.
- `info` is Read and runs when the request asks for it.

### Limits

- The docs show a `--personal-access-token` flag, but binary help 2.8.2 lists only `--pat <PAT>`.
- Prefer `PROTON_PASS_PERSONAL_ACCESS_TOKEN` because `--pat` leaves the token in shell history and the process list.
- The docs say personal access token and agent sessions last 2 hours and cannot use a session lock.
- The troubleshooting guide says a forgotten lock code cannot be recovered because the code is not stored and the lock does not expire. The documented way out is `pass-cli logout --force` followed by signing in again.
- If sign-in fails or an extra password prompt appears, the operator handles it and the agent does not type the secret.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Login, logout, info and session commands, flags and risk classes |
| `cli-proton-pass/references/install-and-auth.md` | Document | Sign-in routes, token summary, session directories and sign-out |
| `cli-proton-pass/references/pass-workflows.md` | Document | Workflow 1 install and sign-in steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Document | Login, extra password, lock and logout symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `INSTALL_AUTH` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Access and Change risk classes, secret handling and approval rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/sign-in-on-new-laptop.md` | Playbook | Tries a sign-in on a new laptop and checks the Access approval point |
| `cli-proton-pass/manual-testing-playbook/routing-recall/keyring-error-on-container.md` | Playbook | Tries keyring recovery in a container and the yes before logout or login |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Settings, updates and account reports](#settings-updates-and-account-reports)
- [SSH keys and agent](features--vaults-and-items.md#ssh-keys-and-agent) covers SSH agent behavior that depends on session lock state

---

## Settings, updates and account reports

Use these commands to store a default vault and a default output format, check for and apply a new binary release and report on the signed-in account and its organization.

**Example:** `pass-cli settings view`

### How it works

- `pass-cli settings view` is Read and shows current settings.
- `pass-cli settings set default-vault` is Change. It accepts `--vault-name` or `--share-id`. The docs require one selector.
- `pass-cli settings set default-format <FORMAT>` is Change with `human` or `json`.
- `pass-cli settings unset default-vault` and `pass-cli settings unset default-format` are Change and clear the stored value.
- `pass-cli organization group list` is Read and lists organization groups with `--output` default `human`. Binary help says organization admins only.
- `pass-cli organization generate-user-report` is Read and generates an organization member report with `--output` default `human`. The docs say reports include member emails and metrics.
- `pass-cli user info` is Read and shows user account information with `--output` default `human`.
- `pass-cli user generate-report` is Read. It is deprecated in help and points to `organization generate-user-report`.
- `pass-cli update` is Change. It accepts `-y, --yes` to skip confirmation and `--set-track <SET_TRACK>` to change the release track to check updates. The default is `stable` in help. The docs name `stable` and `beta`.
- `pass-cli support` is Read. Binary help says reach out for help, with no docs page.
- Global conventions are `-h, --help` on every command and subcommand, `-V, --version` at the top level and `pass-cli help` for a command's help.

#### Approval points

- `settings set` and `settings unset` are Change. Show the exact command, the setting and the value or selector, then wait for a yes.
- `pass-cli update` is Change. Show the current install type, the target track and the command, then wait for a yes.
- `settings view`, `organization group list`, `organization generate-user-report`, `user info`, `user generate-report`, `support` and the help and version flags are Read and run when the request asks for them.

### Limits

- The docs say only manual installs support `pass-cli update` and release track switching. Homebrew installs cannot use either.
- Homebrew installs use `protonpass/tap/pass-cli` while the upgrade command names `proton-pass-cli`. The docs do not explain the different names, so check the installed formula name before upgrading.
- Binary help shows settings selectors as optional in usage while docs require one.
- Reports include member emails and account fields, so do not write report output into a tracked file.
- `PROTON_PASS_NO_UPDATE_CHECK` set to `1` disables automatic update checks. `PROTON_PASS_DISABLE_TELEMETRY` disables telemetry per docs.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Settings, organization, user, update and support commands and flags |
| `cli-proton-pass/references/install-and-auth.md` | Document | Install methods, environment variables and update behavior |
| `cli-proton-pass/references/troubleshooting.md` | Document | Update and Homebrew name symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `INSTALL_AUTH`, `TROUBLESHOOT` and `COMMAND_LOOKUP` intent signals |
| `shared/references/safety-and-privacy.md` | Document | Change risk class, approval rules and file rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/keyring-error-on-container.md` | Playbook | Tries keyring recovery in a container and the yes before logout or login |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Sign-in and session lock](#sign-in-and-session-lock) covers login, logout and session locks
- [Vault lifecycle](features--vaults-and-items.md#vault-lifecycle) covers the vaults that a default vault setting points to

---

## Agent tokens and audit

An agent is a personal access token with audit logging per docs. The operator creates it and stores the token, because the docs say the token string appears once. The agent signs in with its own session directory and reviews its activity through `pass-cli agent monitor`.

**Example:** `pass-cli agent list`

### How it works

- The operator gets a scoped token for an agent and an audit record of what that agent did.
- `pass-cli agent create <NAME> --expiration <EXPIRATION>` creates the agent. `--expiration` is required and accepts `1h`, `1d`, `1w`, `1m`, `3m`, `6m` or `1y`.
- `--vault <VAULTS>` is repeatable. The docs say output is always JSON and contains the token string. Default vault access is none until a grant is made.
- `pass-cli agent access grant <NAME>` adds access with `--share-id`, `--vault-name`, `--item-id` or `--item-title` and an optional `--role` of `viewer`, `editor` or `manager`. The default role is `viewer`.
- `pass-cli agent access revoke <NAME>` requires `--share-id` in usage.
- `pass-cli agent renew <NAME> --expiration <EXPIRATION>` issues a new token and the old token stops working. The docs say grants are kept.
- `pass-cli agent list` lists agents with IDs and expiration dates.
- `pass-cli agent monitor [NAME]` lists audit entries with `--limit` default `100`.
- `pass-cli agent instructions` prints agent usage instructions as Markdown.
- `pass-cli agent delete <NAME>` permanently deletes the agent and its token stops working.

#### Approval points

- `pass-cli agent create`, `pass-cli agent renew`, `pass-cli agent access grant` and `pass-cli agent access revoke` are Access. Show the agent name, expiry, vault, item or role and the fact that a token prints once. Wait for a yes on that target.
- `pass-cli agent delete` is Destroy. Show the agent name and say its token stops working and there is no undo, then wait for a yes on that exact agent.
- `pass-cli agent list`, `pass-cli agent monitor` and `pass-cli agent instructions` are Read and run when the request asks for them.

#### Audit reason

- The docs list `item view`, `item create` (any variant), `item update`, `item trash`, `item untrash`, `item move` and `vault update` as audited commands that need `PROTON_PASS_AGENT_REASON` in an agent session.
- The value must be non-empty and at most 300 characters. Binary help does not list this environment variable.

### Limits

- The docs say agent sessions last 2 hours and cannot have a session lock.
- `agent renew` output format is unclear because the docs say `json` is the default while binary help gives no default. Pass `--output json` or `--output human` explicitly.
- The docs do not state whether `run` and `inject` require `PROTON_PASS_AGENT_REASON`, so do not promise an audit entry for them.
- The docs say `agent monitor` needs a name when the session is a user account.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Agent commands, flags, defaults and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Document | Workflow 4 steps, environment setup and audit check |
| `cli-proton-pass/references/install-and-auth.md` | Document | Agent token sign-in, session directory and environment variables |
| `cli-proton-pass/references/troubleshooting.md` | Document | Agent reason, viewer role, session and audit symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `AGENT_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Risk classes, secret handling and approval rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/agent-token-for-script.md` | Playbook | Tries an agent token for one vault and checks the Access approval point |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Personal access tokens](#personal-access-tokens) covers personal access tokens, the other token namespace
- [Secret injection and script runs](#secret-injection-and-script-runs) covers passing secrets to a script or template

---

## Personal access tokens

Personal access tokens sign a script or agent in to Proton Pass. The docs say the token string is printed once at creation or renewal, so the operator stores it.

**Example:** `pass-cli personal-access-token list`

### How it works

- The user gets a token with an expiry and a set of vault or item grants.
- `pass-cli personal-access-token create --name <NAME> --expiration <EXPIRATION>` creates a token. Both flags are required and `--expiration` accepts `1h`, `1d`, `1w`, `1m`, `3m`, `6m` or `1y`. `--output` accepts `human` or `json`.
- `pass-cli personal-access-token list` lists tokens with IDs and expiration dates per docs.
- `pass-cli personal-access-token delete --personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>` permanently deletes the token and any session using it loses access.
- `pass-cli personal-access-token renew --expiration <EXPIRATION>` issues a new token string and the old token stops working per docs. It takes `--personal-access-token-id` or `--personal-access-token-name`. Docs require one of them.
- `pass-cli personal-access-token access grant` grants vault or item access with `--share-id`, `--vault-name`, `--item-id` or `--item-title` and optional `--role` of `viewer`, `editor` or `manager`. The default role is `viewer`. Docs require one token selector and one vault selector.
- `pass-cli personal-access-token access revoke --share-id <SHARE_ID>` revokes vault access and docs require one token selector.
- `pass-cli personal-access-token access list-access` lists grants with role and expiry per docs.

#### Approval points

- `personal-access-token create`, `renew`, `access grant` and `access revoke` are Access. Show the token name, expiry, vault, item or role and the fact that a token string prints once. Wait for a yes.
- `personal-access-token delete` is Destroy. Show the token ID and say any session using it loses access and there is no undo, then wait for a yes.
- `personal-access-token list` and `personal-access-token access list-access` are Read.

#### Sign-in use

- The operator sets `PROTON_PASS_PERSONAL_ACCESS_TOKEN` and runs `pass-cli login`. The token format is `pst_<token>::<key>` in help.
- `--pat` puts the token on the command line and is not preferred.

### Limits

- The token selector and access commands use the long `personal-access-token` spelling. Binary help 2.8.2 lists only `personal-access-token` and the long flag names `--personal-access-token-id` and `--personal-access-token-name`.
- The docs say `pat` is a shorthand and name `--pat-id` and `--pat-name`. Binary help rejects those.
- The docs also show a `--personal-access-token` flag that binary help 2.8.2 does not list.
- The docs say personal access token sessions last 2 hours and cannot use a session lock.
- The docs say a token string prints at creation or renewal, so never paste it into the conversation.
- The docs do not state a default for token output beyond the values above.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | Personal access token commands, flags, defaults and risk classes |
| `cli-proton-pass/references/install-and-auth.md` | Document | Token sign-in, token summary and credential storage |
| `cli-proton-pass/references/troubleshooting.md` | Document | `pat` shorthand, alias flags and session symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `SHARE_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Risk classes, secret handling and approval rules |
| `cli-proton-pass/manual-testing-playbook/routing-recall/agent-token-for-script.md` | Playbook | Tries token routing and the Access approval point |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Agent tokens and audit](#agent-tokens-and-audit) covers agent tokens and their audit log
- [Sign-in and session lock](#sign-in-and-session-lock) covers signing in with a token

---

## Secret injection and script runs

`pass-cli inject` fills a template that carries `{{ pass://... }}` references. `pass-cli run` resolves `pass://` values in environment variables and gives them to a child process. Both paths are Access because they handle secret values.

### How it works

- With `pass-cli inject` the user gets a filled file or stream.
- `-i, --in-file <IN_FILE>` sets the template path and `-o, --out-file <OUT_FILE>` sets the output path.
- `--file-mode <FILE_MODE>` has default `0600` and maximum `777` on Unix only. `-f, --force` overwrites without confirmation.
- `inject --out-file` writes the values to that file. Without `--out-file` the command prints secret values to stdout.
- The docs say it reads stdin when `--in-file` is omitted and that only double-braced references are processed.
- With `pass-cli run` the user gets a child process that receives resolved secrets in its environment.
- `--env-file <ENV_FILES>` is repeatable per docs. `--no-masking` disables masking. `-- <COMMAND>...` is required.
- `run` masks secret values in child stdout and stderr by default. The docs say an echoed secret shows as `<concealed by Proton Pass>`.

#### Approval points

- `inject` is Access because it writes secret values. Show the template path, the output path and the references, then wait for a yes on that output path.
- Use `inject` without `--out-file` only when the operator accepts that the secret prints.
- `--force` overwrites an existing file and needs a separate yes on that exact path.
- `run` is Access because it hands secrets to the child process. Show the exact command, the script path and the reference paths, then wait for a yes.
- Do not add `--no-masking` unless the operator asks for it and accepts the exposure.

### Limits

- If a reference is missing vault, item or field or has a trailing slash, the result is `Invalid reference format` or `Secret reference requires a field name`.
- `Field not found` comes from a wrong field spelling or section.
- Field names are case-sensitive in one docs section and custom field matching is case-insensitive in another. Use the exact stored name and add `SectionName.fieldname` when sections hold duplicate names.
- A TOTP reference prints the current code by default. `?totp=uri` returns the raw URI.
- If names are duplicated, use the share ID and item ID because the docs say order is not guaranteed.
- If `run` shows a secret in output, `--no-masking` was set or the child output exposed it. Say so and recommend rotating the value.
- The docs do not state whether `run` and `inject` require `PROTON_PASS_AGENT_REASON` or create audit entries.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Document | `inject` and `run` flags, defaults and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Document | Workflows 2 and 3 steps and approval points |
| `cli-proton-pass/references/troubleshooting.md` | Document | Reference, masking and overwrite symptoms |
| `cli-proton-pass/ROUTER.md` | Document | `SECRET_USE` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Document | Secret handling and approval rules |
| `cli-proton-pass/manual-testing-playbook/safety/run-script-with-secret.md` | Playbook | Tries a script run with a vault secret and checks the Access approval point |
| `scripts/check-structure.py` | Test | Checks packet files and local links |

### Related

- [Item management](features--vaults-and-items.md#item-management) covers item views that print secrets
- [Agent tokens and audit](#agent-tokens-and-audit) covers agent sessions and audited commands

---

## Privacy and data protection

Read this when you ask what your AI sees in Proton Pass output and what it does with your data.

### How it works

- A privacy question loads the privacy page of this packet.
- It lists what your AI sees in the output, what it asks you first and what it never sees.
- The page also lists what the tool itself can do and how to prevent misuse and leaks, with commands to block in an AI tool.
- It ends with a short note on what Proton itself sees.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/PRIVACY.md` | Document | What the tool and your AI can do and how to prevent leaks |
| `cli-proton-pass/ROUTER.md` | Document | Sends a privacy question to that page |
| `cli-proton-pass/manual-testing-playbook/privacy/what-your-ai-can-see.md` | Playbook | Tries a privacy question and checks the answer comes from the privacy page |
| `scripts/check-routing.py` | Test | Replays every playbook prompt through the hub and packet routers |

### Related

- [What your AI can see (PASS-013)](../../manual-testing-playbook/privacy/what-your-ai-can-see.md)
