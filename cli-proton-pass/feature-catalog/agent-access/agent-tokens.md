---
title: "Agent tokens and audit"
description: "Create, list, renew, delete and monitor Proton Pass agent tokens and grant or revoke their vault and item access."
trigger_phrases:
  - "Agent tokens and audit"
  - "proton pass agent token"
  - "pass-cli agent"
  - "proton pass agent monitor"
version: 1.0.0.0
---

# Agent tokens and audit (pass-cli agent)

## 1. OVERVIEW

Create, list, renew, delete and monitor Proton Pass agent tokens and grant or revoke their vault and item access.

An agent is a personal access token with audit logging per docs. The operator creates it and stores the token, because the docs say the token string appears once. The agent then signs in with its own session directory and reviews its activity through `pass-cli agent monitor`.

---

## 2. HOW IT WORKS

### Core Behavior

The operator gets a scoped token for an agent and an audit record of what that agent did. `pass-cli agent create <NAME> --expiration <EXPIRATION>` creates the agent. `--expiration` is required and accepts `1h`, `1d`, `1w`, `1m`, `3m`, `6m` or `1y`. `--vault <VAULTS>` is repeatable. The docs say output is always JSON and contains the token string. Default vault access is none until a grant is made. `pass-cli agent access grant <NAME>` adds access with `--share-id`, `--vault-name`, `--item-id` or `--item-title` and an optional `--role` of `viewer`, `editor` or `manager`. The default role is `viewer`. `pass-cli agent access revoke <NAME>` requires `--share-id` in usage. `pass-cli agent renew <NAME> --expiration <EXPIRATION>` issues a new token and the old token stops working. The docs say grants are kept. `pass-cli agent list` lists agents with IDs and expiration dates, `pass-cli agent monitor [NAME]` lists audit entries with `--limit` default `100` and `pass-cli agent instructions` prints agent usage instructions as Markdown. `pass-cli agent delete <NAME>` permanently deletes the agent and its token stops working.

### Approval Points

`pass-cli agent create`, `pass-cli agent renew`, `pass-cli agent access grant` and `pass-cli agent access revoke` are Access. Show the agent name, expiry, vault, item or role and the fact that a token prints once. Wait for a yes on that target. `pass-cli agent delete` is Destroy. Show the agent name and say its token stops working and there is no undo, then wait for a yes on that exact agent. `pass-cli agent list`, `pass-cli agent monitor` and `pass-cli agent instructions` are Read and run when the request asks for them.

### Audit Reason

The docs list `item view`, `item create` (any variant), `item update`, `item trash`, `item untrash`, `item move` and `vault update` as audited commands that need `PROTON_PASS_AGENT_REASON` in an agent session. The value must be non-empty and at most 300 characters. Binary help does not list this environment variable.

### Edge Cases and Known Gaps

The docs say agent sessions last 2 hours and cannot have a session lock. `agent renew` output format is unclear because the docs say `json` is the default while binary help gives no default, so pass `--output json` or `--output human` explicitly. The docs do not state whether `run` and `inject` require `PROTON_PASS_AGENT_REASON`, so do not promise an audit entry for them. The docs say `agent monitor` needs a name when the session is a user account.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Agent Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `agent-access/agent-tokens.md`

Related references:
- [personal-access-tokens.md](personal-access-tokens.md) covers personal access tokens, the other token namespace
- [secret-injection.md](../secrets/secret-injection.md) covers passing secrets to a script or template
