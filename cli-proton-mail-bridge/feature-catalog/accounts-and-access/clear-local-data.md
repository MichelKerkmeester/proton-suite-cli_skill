---
title: "Clear Local Data"
description: "Remove every stored account or run a factory reset of local Bridge data."
trigger_phrases:
  - "Clear Local Data"
  - "bridge clear accounts"
  - "bridge clear everything"
  - "reset proton mail bridge"
  - "bridge factory reset"
version: 1.0.0.0
---

# Clear Local Data (clear accounts, clear everything)

## 1. OVERVIEW

Remove every stored account or run a factory reset of local Bridge data.

The operator uses these commands for a clean start after a sign-out or when local Bridge state needs to go. Both commands are Destroy actions because they remove data for good and restart or clear local state. The command waits for a yes on the exact target after the agent states what is lost and asks about a backup.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Source aliases | Risk | Effect and prompt |
|---|---|---|---|
| `clear accounts` | `a`, `k`, `keychain` | Destroy | Asks `Do you really want remove all accounts?` then removes every account from the keychain. Prints `Keychain cleared` |
| `clear everything` | `a`, `k`, `keychain` | Destroy | Asks `Do you really want remove everything?` then runs a factory reset and restarts. Prints `Everything cleared` |

### Approval And Safety

Show the exact command and wait for a yes on that target. A yes for `clear accounts` is not a yes for `clear everything`. Before the Destroy command, state plainly that cached mail and settings go away, ask whether a backup of needed mail exists and name the loss. The operator confirms in the shell at the Bridge prompt.

### Known Gaps

The source registers the same three aliases on both subcommands, so the operator types the full subcommand name to avoid ambiguity. `clear everything` is a Bridge factory reset and restart, not an OS uninstall. The Proton sources give no uninstall command. `clear everything` does not remove the OS app itself. Sign in again with `login` or configure the mail client again after either clear.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Exact commands, aliases, prompts, outputs and risk classes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Sign-out command table, Destroy guidance and uninstall limits. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Reset local Bridge data workflow with approval point. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Documentation difference for the shared clear aliases. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/safety/clear-all-local-data.md` | Manual playbook | Checks that `clear everything` is named as Destroy and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Accounts And Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `accounts-and-access/clear-local-data.md`

Related references:
- [sign-in-and-account-status.md](sign-in-and-account-status.md) covers sign-in after a clear.
- [sign-out-delete-and-repair.md](sign-out-delete-and-repair.md) covers logout, single account delete and repair.
