---
title: "Personal access tokens"
description: "Create, list, renew, delete and grant vault or item access for Proton Pass personal access tokens."
trigger_phrases:
  - "Personal access tokens"
  - "proton pass personal access token"
  - "pass-cli personal-access-token"
  - "proton pass pat"
version: 1.0.0.0
---

# Personal access tokens (pass-cli personal-access-token)

## 1. OVERVIEW

Create, list, renew, delete and grant vault or item access for Proton Pass personal access tokens.

Personal access tokens sign a script or agent in to Proton Pass. The docs say the token string is printed once at creation or renewal, so the operator stores it. The token selector and access commands use the long `personal-access-token` spelling in binary help.

---

## 2. HOW IT WORKS

### Core Behavior

The user gets a token with an expiry and a set of vault or item grants. `pass-cli personal-access-token create --name <NAME> --expiration <EXPIRATION>` creates a token. Both flags are required and `--expiration` accepts `1h`, `1d`, `1w`, `1m`, `3m`, `6m` or `1y`. `--output` accepts `human` or `json`. `pass-cli personal-access-token list` lists tokens with IDs and expiration dates per docs. `pass-cli personal-access-token delete --personal-access-token-id <PERSONAL_ACCESS_TOKEN_ID>` permanently deletes the token and any session using it loses access. `pass-cli personal-access-token renew --expiration <EXPIRATION>` issues a new token string and the old token stops working per docs. It takes `--personal-access-token-id` or `--personal-access-token-name`, and docs require one of them. `pass-cli personal-access-token access grant` grants vault or item access with `--share-id`, `--vault-name`, `--item-id` or `--item-title` and optional `--role` of `viewer`, `editor` or `manager`. The default role is `viewer`. Docs require one token selector and one vault selector. `pass-cli personal-access-token access revoke --share-id <SHARE_ID>` revokes vault access and docs require one token selector. `pass-cli personal-access-token access list-access` lists grants with role and expiry per docs.

### Approval Points

`personal-access-token create`, `renew`, `access grant` and `access revoke` are Access. Show the token name, expiry, vault, item or role and the fact that a token string prints once. Wait for a yes. `personal-access-token delete` is Destroy. Show the token ID and say any session using it loses access and there is no undo, then wait for a yes. `personal-access-token list` and `personal-access-token access list-access` are Read.

### Sign-In Use

The operator sets `PROTON_PASS_PERSONAL_ACCESS_TOKEN` and runs `pass-cli login`. The token format is `pst_<token>::<key>` in help. `--pat` puts the token on the command line and is not preferred. The docs also show a `--personal-access-token` flag that binary help 2.8.2 does not list. The docs say personal access token sessions last 2 hours and cannot use a session lock.

### Edge Cases and Known Gaps

Binary help 2.8.2 lists only `personal-access-token` and the long flag names `--personal-access-token-id` and `--personal-access-token-name`. The docs say `pat` is a shorthand and name `--pat-id` and `--pat-name`, and those are rejected by binary help. The docs say a token string prints at creation or renewal, so never paste it into the conversation. The docs do not state a default for token output beyond the values above.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Agent Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `agent-access/personal-access-tokens.md`

Related references:
- [agent-tokens.md](agent-tokens.md) covers agent tokens and their audit log
- [sign-in-and-session.md](../install-and-auth/sign-in-and-session.md) covers signing in with a token
