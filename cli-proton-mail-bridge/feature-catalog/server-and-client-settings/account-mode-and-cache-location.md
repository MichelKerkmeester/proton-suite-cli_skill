---
title: "Account Mode And Cache Location"
description: "Switch account address mode and choose the message cache folder."
trigger_phrases:
  - "Account Mode And Cache Location"
  - "bridge change mode"
  - "bridge change change-location"
  - "bridge message cache folder"
  - "bridge combined address mode"
version: 1.0.1.0
---

# Account Mode And Cache Location (change mode, change change-location)

## 1. OVERVIEW

Switch account address mode and choose the message cache folder.

The operator uses these commands to toggle combined and split address mode for an account or to move the message cache to another existing folder. Both commands are Change actions and wait for a yes before they run.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Aliases | Argument | Risk | Effect and prompt |
|---|---|---|---|---|
| `change mode` | `m` | optional index or account name | Change | Toggles combined and split address mode. Asks `Are you sure you want to change the mode for account <user> to <mode>?` |
| `change change-location` | none | none | Change | Prints the current message cache folder and prompts `Enter a new location for the message cache: `. The path must be an existing directory |

### Approval And Gaps

Show the exact command and target and wait for a yes before the command runs. For `change mode`, name the account and the mode. For `change change-location`, name the folder. The operator enters the confirmation or path at the Bridge prompt. The new cache path must already exist as a directory. The source lists no other check for the path.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Change commands, prompts and risk classes. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Change command context and documentation differences. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/move-cache-folder.md` | Manual playbook | Checks that a cache move request proposes `change change-location` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Server And Client Settings
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `server-and-client-settings/account-mode-and-cache-location.md`

Related references:
- [ports-and-transport-security.md](ports-and-transport-security.md) covers port and security changes.
- [mail-visibility-updates-and-telemetry.md](mail-visibility-updates-and-telemetry.md) covers All Mail visibility and update settings.
