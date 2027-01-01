---
title: "cli-proton-pass: INSTALL AUTH AND AGENT ACCESS"
description: "Feature catalog for INSTALL AND AUTH and AGENT ACCESS."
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

# cli-proton-pass: INSTALL AUTH AND AGENT ACCESS

## Sign-in and session lock

**Sign-in and session lock (pass-cli login / logout / info / session)**

Sign in to the Proton Pass CLI, check session information, sign out and lock or unlock the session.

The operator signs in through a browser flow or with a personal access token in an environment variable. The session commands then show session state, sign out or add and remove a local lock that asks for a lock code. The agent never asks for, types or stores a password, 2FA code, recovery phrase or token.

### How It Works

#### Core Behavior

`pass-cli login` is Access. Without `--pat` it uses web login per help and prints a URL. The operator opens the URL and completes the flow in a browser. The docs say web login supports SSO, two-factor authentication and hardware security keys. For a Proton Pass extra password the docs give three routes: `PROTON_PASS_EXTRA_PASSWORD`, `PROTON_PASS_EXTRA_PASSWORD_FILE` or an interactive prompt, with three attempts before logout. `--pat <PAT>` takes a token in the form `pst_<token>::<key>`, and the docs also document `PROTON_PASS_PERSONAL_ACCESS_TOKEN` through the environment. `pass-cli logout` is Access and ends the session and removes local session data. `--force` continues local cleanup when remote logout fails, and the docs warn that a forced logout leaves the session listed on the account active sessions page. `pass-cli info` is Read. It accepts `-o, --output` of `human` or `json` and shows session information, including account fields per docs. `pass-cli session create-lock` is Change. It accepts `--idle-timeout` default `300` with minimum `30` and maximum `900` seconds, and creates a session lock with a lock code typed at the prompt. `pass-cli session lock` is Change and locks the session now, and requires an existing lock. `pass-cli session unlock` is Change and unlocks with the lock code typed at the prompt. `pass-cli session remove-lock` is Change and removes the session lock, prompting for the current lock code.

#### Approval Points

`login` and `logout` are Access. Show which account or session changes and wait for a yes. The operator runs the browser flow and types every secret at the prompt. `session create-lock`, `session lock`, `session unlock` and `session remove-lock` are Change. Show the exact command, the idle timeout for a new lock and that the lock code is typed at the prompt, then wait for a yes. `info` is Read and runs when the request asks for it.

#### Edge Cases and Known Gaps

The docs show a `--personal-access-token` flag, but binary help 2.8.2 lists only `--pat <PAT>`. Prefer `PROTON_PASS_PERSONAL_ACCESS_TOKEN` because `--pat` leaves the token in shell history and the process list. The docs say personal access token and agent sessions last 2 hours and cannot use a session lock. The troubleshooting guide says a forgotten lock code cannot be recovered because the code is not stored and the lock does not expire, and the documented way out is `pass-cli logout --force` followed by signing in again. A logout that fails because remote logout does not complete is handled with `pass-cli logout --force`, with the warning that the session stays listed in active sessions. If sign-in fails or an extra password prompt appears, the operator handles it and the agent does not type the secret.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Login, logout, info and session commands, flags and risk classes |
| `cli-proton-pass/references/install-and-auth.md` | Shared | Sign-in routes, token summary, session directories and sign-out |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 1 install and sign-in steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Login, extra password, lock and logout symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `INSTALL_AUTH` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access and Change risk classes, secret handling and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/sign-in-on-new-laptop.md` | Manual playbook | Checks routing and the Access approval point for sign-in |
| `cli-proton-pass/manual-testing-playbook/routing-recall/keyring-error-on-container.md` | Manual playbook | Checks routing and the Access approval point for keyring recovery |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

### Related

- [Settings, updates and account reports](#settings-updates-and-account-reports) covers settings, updates and account reports
- [SSH keys and agent](feature-catalog.md#ssh-keys-and-agent) covers SSH agent behavior that depends on session lock state

## Settings, updates and account reports

**Settings, updates and account reports (pass-cli settings / update / support / organization / user)**

View and change Proton Pass CLI settings, check for updates, show support help and list organization and user reports.

The settings commands store a default vault and a default output format. The update command checks for and applies a new binary release. The organization and user commands report on the signed-in account and its organization. Every command and subcommand also accepts `-h, --help`, and the top level accepts `-V, --version` and `pass-cli help`.

### How It Works

#### Core Behavior

`pass-cli settings view` is Read and shows current settings. `pass-cli settings set default-vault` is Change. It accepts `--vault-name` or `--share-id`, and the docs require one selector. `pass-cli settings set default-format <FORMAT>` is Change with `human` or `json`. `pass-cli settings unset default-vault` and `pass-cli settings unset default-format` are Change and clear the stored value. `pass-cli organization group list` is Read and lists organization groups with `--output` default `human`. Binary help says organization admins only. `pass-cli organization generate-user-report` is Read and generates an organization member report with `--output` default `human`. The docs say reports include member emails and metrics. `pass-cli user info` is Read and shows user account information with `--output` default `human`. `pass-cli user generate-report` is Read, is deprecated in help and points to `organization generate-user-report`. `pass-cli update` is Change. It accepts `-y, --yes` to skip confirmation and `--set-track <SET_TRACK>` to change the release track to check updates, with default `stable` in help and docs naming `stable` and `beta`. `pass-cli support` is Read, and binary help says reach out for help with no docs page. Global conventions are `-h, --help` on every command and subcommand, `-V, --version` at the top level and `pass-cli help` for a command's help.

#### Approval Points

`settings set` and `settings unset` are Change. Show the exact command, the setting and the value or selector, then wait for a yes. `pass-cli update` is Change. Show the current install type, the target track and the command, then wait for a yes. `settings view`, `organization group list`, `organization generate-user-report`, `user info`, `user generate-report`, `support` and the help and version flags are Read and run when the request asks for them.

#### Edge Cases and Known Gaps

The docs say only manual installs support `pass-cli update` and release track switching, and Homebrew installs cannot use either. Homebrew installs use `protonpass/tap/pass-cli` while the upgrade command names `proton-pass-cli`, and the docs do not explain the different names, so check the installed formula name before upgrading. `user generate-report` is deprecated in favor of `organization generate-user-report`. The support command has no docs page. Binary help shows settings selectors as optional in usage while docs require one. Reports include member emails and account fields, so do not write report output into a tracked file. `PROTON_PASS_NO_UPDATE_CHECK` set to `1` disables automatic update checks, and `PROTON_PASS_DISABLE_TELEMETRY` disables telemetry per docs.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Settings, organization, user, update and support commands and flags |
| `cli-proton-pass/references/install-and-auth.md` | Shared | Install methods, environment variables and update behavior |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Update and Homebrew name symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `INSTALL_AUTH`, `TROUBLESHOOT` and `COMMAND_LOOKUP` intent signals |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class, approval rules and file rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/keyring-error-on-container.md` | Manual playbook | Checks routing and the Access approval point for a keyring and sign-in fix |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

### Related

- [Sign-in and session lock](#sign-in-and-session-lock) covers login, logout and session locks
- [Vault lifecycle](features--vaults-and-items.md#vault-lifecycle) covers the vaults that a default vault setting points to

## Agent tokens and audit

**Agent tokens and audit (pass-cli agent)**

Create, list, renew, delete and monitor Proton Pass agent tokens and grant or revoke their vault and item access.

An agent is a personal access token with audit logging per docs. The operator creates it and stores the token, because the docs say the token string appears once. The agent then signs in with its own session directory and reviews its activity through `pass-cli agent monitor`.

### How It Works

#### Core Behavior

The operator gets a scoped token for an agent and an audit record of what that agent did. `pass-cli agent create <NAME> --expiration <EXPIRATION>` creates the agent. `--expiration` is required and accepts `1h`, `1d`, `1w`, `1m`, `3m`, `6m` or `1y`. `--vault <VAULTS>` is repeatable. The docs say output is always JSON and contains the token string. Default vault access is none until a grant is made. `pass-cli agent access grant <NAME>` adds access with `--share-id`, `--vault-name`, `--item-id` or `--item-title` and an optional `--role` of `viewer`, `editor` or `manager`. The default role is `viewer`. `pass-cli agent access revoke <NAME>` requires `--share-id` in usage. `pass-cli agent renew <NAME> --expiration <EXPIRATION>` issues a new token and the old token stops working. The docs say grants are kept. `pass-cli agent list` lists agents with IDs and expiration dates, `pass-cli agent monitor [NAME]` lists audit entries with `--limit` default `100` and `pass-cli agent instructions` prints agent usage instructions as Markdown. `pass-cli agent delete <NAME>` permanently deletes the agent and its token stops working.

#### Approval Points

`pass-cli agent create`, `pass-cli agent renew`, `pass-cli agent access grant` and `pass-cli agent access revoke` are Access. Show the agent name, expiry, vault, item or role and the fact that a token prints once. Wait for a yes on that target. `pass-cli agent delete` is Destroy. Show the agent name and say its token stops working and there is no undo, then wait for a yes on that exact agent. `pass-cli agent list`, `pass-cli agent monitor` and `pass-cli agent instructions` are Read and run when the request asks for them.

#### Audit Reason

The docs list `item view`, `item create` (any variant), `item update`, `item trash`, `item untrash`, `item move` and `vault update` as audited commands that need `PROTON_PASS_AGENT_REASON` in an agent session. The value must be non-empty and at most 300 characters. Binary help does not list this environment variable.

#### Edge Cases and Known Gaps

The docs say agent sessions last 2 hours and cannot have a session lock. `agent renew` output format is unclear because the docs say `json` is the default while binary help gives no default, so pass `--output json` or `--output human` explicitly. The docs do not state whether `run` and `inject` require `PROTON_PASS_AGENT_REASON`, so do not promise an audit entry for them. The docs say `agent monitor` needs a name when the session is a user account.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Agent commands, flags, defaults and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 4 steps, environment setup and audit check |
| `cli-proton-pass/references/install-and-auth.md` | Shared | Agent token sign-in, session directory and environment variables |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Agent reason, viewer role, session and audit symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `AGENT_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/agent-token-for-script.md` | Manual playbook | Checks routing and the Access approval point for an agent token |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

### Related

- [Personal access tokens](#personal-access-tokens) covers personal access tokens, the other token namespace
- [Secret injection and script runs](feature-catalog.md#secret-injection-and-script-runs) covers passing secrets to a script or template

## Personal access tokens

**Personal access tokens (pass-cli personal-access-token)**

Create, list, renew, delete and grant vault or item access for Proton Pass personal access tokens.

Personal access tokens sign a script or agent in to Proton Pass. The docs say the token string is printed once at creation or renewal, so the operator stores it. The token selector and access commands use the long `personal-access-token` spelling in binary help.

### How It Works

#### Core Behavior

The user gets a token with an expiry and a set of vault or item grants. `pass-cli personal-access-token create --name <NAME> --expiration <EXPIRATION>` creates a token. Both flags are required and `--expiration` accepts `1h`, `1d`, `1w`, `1m`, `3m`, `6m` or `1y`. `--output` accepts `human` or `json`. `pass-cli personal-access-token list` lists tokens with IDs and expiration dates per docs. `pass-cli personal-access-token delete --personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>` permanently deletes the token and any session using it loses access. `pass-cli personal-access-token renew --expiration <EXPIRATION>` issues a new token string and the old token stops working per docs. It takes `--personal-access-token-id` or `--personal-access-token-name`, and docs require one of them. `pass-cli personal-access-token access grant` grants vault or item access with `--share-id`, `--vault-name`, `--item-id` or `--item-title` and optional `--role` of `viewer`, `editor` or `manager`. The default role is `viewer`. Docs require one token selector and one vault selector. `pass-cli personal-access-token access revoke --share-id <SHARE_ID>` revokes vault access and docs require one token selector. `pass-cli personal-access-token access list-access` lists grants with role and expiry per docs.

#### Approval Points

`personal-access-token create`, `renew`, `access grant` and `access revoke` are Access. Show the token name, expiry, vault, item or role and the fact that a token string prints once. Wait for a yes. `personal-access-token delete` is Destroy. Show the token ID and say any session using it loses access and there is no undo, then wait for a yes. `personal-access-token list` and `personal-access-token access list-access` are Read.

#### Sign-In Use

The operator sets `PROTON_PASS_PERSONAL_ACCESS_TOKEN` and runs `pass-cli login`. The token format is `pst_<token>::<key>` in help. `--pat` puts the token on the command line and is not preferred. The docs also show a `--personal-access-token` flag that binary help 2.8.2 does not list. The docs say personal access token sessions last 2 hours and cannot use a session lock.

#### Edge Cases and Known Gaps

Binary help 2.8.2 lists only `personal-access-token` and the long flag names `--personal-access-token-id` and `--personal-access-token-name`. The docs say `pat` is a shorthand and name `--pat-id` and `--pat-name`, and those are rejected by binary help. The docs say a token string prints at creation or renewal, so never paste it into the conversation. The docs do not state a default for token output beyond the values above.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Personal access token commands, flags, defaults and risk classes |
| `cli-proton-pass/references/install-and-auth.md` | Shared | Token sign-in, token summary and credential storage |
| `cli-proton-pass/references/troubleshooting.md` | Shared | `pat` shorthand, alias flags and session symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SHARE_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/agent-token-for-script.md` | Manual playbook | Checks token routing and the Access approval point |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

### Related

- [Agent tokens and audit](#agent-tokens-and-audit) covers agent tokens and their audit log
- [Sign-in and session lock](#sign-in-and-session-lock) covers signing in with a token
