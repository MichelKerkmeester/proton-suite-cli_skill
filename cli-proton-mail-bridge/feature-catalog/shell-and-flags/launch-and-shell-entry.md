---
title: "Launch And Shell Entry"
description: "Launch Bridge into its interactive shell, show version and read top level help."
trigger_phrases:
  - "Launch And Shell Entry"
  - "launch proton mail bridge"
  - "protonmail-bridge --cli"
  - "protonmail-bridge --version"
  - "bridge shell welcome banner"
version: 1.0.1.0
---

# Launch And Shell Entry (protonmail-bridge --cli, --version, --help)

## 1. OVERVIEW

Launch Bridge into its interactive shell, show version and read top level help.

The operator uses this feature to open the shell that accepts every other Bridge command, to check the installed version before relying on packet behavior and to read the visible flag list. Bridge 3.27.3 is the version the packet describes. Bridge needs a paid Proton plan that includes Proton Mail.

---

## 2. HOW IT WORKS

### What You Get

The operator gets the interactive shell, the installed version or the visible flag list. The launch commands from the command reference are:

| System | Launch command |
|---|---|
| Linux | `protonmail-bridge --cli` |
| macOS | `'/Applications/Proton Mail Bridge.app/Contents/MacOS/Proton Mail Bridge' --cli` |
| Windows | `"%programfiles%\Proton AG\Proton Mail Bridge\proton-bridge.exe" --cli` |

`--cli` has alias `-c` and starts the interactive shell with a welcome banner that names Proton Mail Bridge. `--version` has alias `-v` and prints `Proton Mail Bridge <version>`. `--help` has alias `-h` and shows help.

### Risk And Approval

`--cli` is a Change action. Show the exact launch command and wait for a yes before it runs. `--version` and `--help` are Read actions and run when the request asks for them. Omitting `--cli` starts the GUI instead of the shell.

### Known Gaps

The macOS support page prints an en dash before `c` in its launch line. That copied line fails because the parser needs two ASCII hyphens. The packet records this difference in the reference files and does not claim the copied line works.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Launch commands, `--cli`, `--version` and `--help` flags with risk classes. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Launch paths per system and the macOS en dash warning. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Documentation differences for the macOS line and shell launch. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/launch-bridge-shell.md` | Manual playbook | Checks that a shell launch request names `protonmail-bridge --cli` and waits for a yes. |
| `cli-proton-mail-bridge/manual-testing-playbook/holdout/mac-support-page-line.md` | Manual playbook | Checks the unusual wording case for the macOS support page launch line. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Shell And Flags
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `shell-and-flags/launch-and-shell-entry.md`

Related references:
- [binary-flags-and-logging.md](binary-flags-and-logging.md) covers the remaining binary launch flags.
- [sign-in-and-account-status.md](../accounts-and-access/sign-in-and-account-status.md) covers the sign-in the shell hosts.
