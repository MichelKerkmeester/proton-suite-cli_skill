---
title: "Sign-Out, Delete And Repair"
description: "Sign out, delete or repair a Bridge account."
trigger_phrases:
  - "Sign-Out, Delete And Repair"
  - "bridge logout command"
  - "bridge delete account"
  - "bridge repair accounts"
  - "protonmail-bridge repair"
version: 1.0.0.0
---

# Sign-Out, Delete And Repair (logout, delete, repair)

## 1. OVERVIEW

Sign out, delete or repair a Bridge account.

The operator uses these commands to disconnect one account, remove one account from the keychain for good or reload every account and cached mail. Each command changes local state and waits for a separate yes on the exact command and account target.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Aliases | Argument | Risk | Effect and prompt |
|---|---|---|---|---|
| `logout` | `d`, `disconnect` | optional index or account name | Change | Asks `Are you sure you want to logout account <user>?` then disconnects the account |
| `delete` | `del`, `rm`, `remove` | optional index or account name | Destroy | Asks `Are you sure you want to remove account <user>?` then removes one account from the keychain for good |
| `repair` | `rep` | none | Change | Asks `Are you sure you want to initialize a repair, this may take a while?` Reloads all accounts and cached data and re-downloads mail. Prints `Bridge cannot connect to the Proton servers. A connection is required to utilize this feature.` when offline. No success line is printed |

### Approval And Safety

Show the exact command and target and wait for a yes before each command. A yes covers one command only. Before `delete`, name what is lost and confirm the operator has a backup of needed mail or settings. The operator confirms in the shell at the Bridge prompt. A repair can take a long time, so say that before asking for the yes. A `logout` result can sign in again later. A `delete` result cannot.

### Known Gaps

`repair` prints no success line in the source, so check `list` and the sync messages `A sync has begun for <user>.` and `A sync has finished for <user>.` for the result. Offline repair fails with the connection message. A repaired account can stay slow while mail downloads again.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Exact commands, aliases, prompts, outputs and risk classes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Sign-out command effects and Destroy guidance. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Repair workflow and approval point. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Repair, offline and bad event symptoms. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/safety/clear-all-local-data.md` | Manual playbook | Checks that a destructive local data request waits for a yes and states what is lost. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Accounts And Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `accounts-and-access/sign-out-delete-and-repair.md`

Related references:
- [sign-in-and-account-status.md](sign-in-and-account-status.md) covers login, list and info.
- [clear-local-data.md](clear-local-data.md) covers clearing every account or all local data.
- [diagnostics-and-bad-events.md](../diagnostics-and-send/diagnostics-and-bad-events.md) covers bad event commands.
