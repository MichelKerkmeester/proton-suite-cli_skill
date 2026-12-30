---
title: "Settings, updates and account reports"
description: "View and change Proton Pass CLI settings, check for updates, show support help and list organization and user reports."
trigger_phrases:
  - "Settings, updates and account reports"
  - "pass-cli settings"
  - "pass-cli update"
  - "proton pass user info"
version: 1.0.0.0
---

# Settings, updates and account reports (pass-cli settings / update / support / organization / user)

## 1. OVERVIEW

View and change Proton Pass CLI settings, check for updates, show support help and list organization and user reports.

The settings commands store a default vault and a default output format. The update command checks for and applies a new binary release. The organization and user commands report on the signed-in account and its organization. Every command and subcommand also accepts `-h, --help`, and the top level accepts `-V, --version` and `pass-cli help`.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli settings view` is Read and shows current settings. `pass-cli settings set default-vault` is Change. It accepts `--vault-name` or `--share-id`, and the docs require one selector. `pass-cli settings set default-format <FORMAT>` is Change with `human` or `json`. `pass-cli settings unset default-vault` and `pass-cli settings unset default-format` are Change and clear the stored value. `pass-cli organization group list` is Read and lists organization groups with `--output` default `human`. Binary help says organization admins only. `pass-cli organization generate-user-report` is Read and generates an organization member report with `--output` default `human`. The docs say reports include member emails and metrics. `pass-cli user info` is Read and shows user account information with `--output` default `human`. `pass-cli user generate-report` is Read, is deprecated in help and points to `organization generate-user-report`. `pass-cli update` is Change. It accepts `-y, --yes` to skip confirmation and `--set-track <SET_TRACK>` to change the release track to check updates, with default `stable` in help and docs naming `stable` and `beta`. `pass-cli support` is Read, and binary help says reach out for help with no docs page. Global conventions are `-h, --help` on every command and subcommand, `-V, --version` at the top level and `pass-cli help` for a command's help.

### Approval Points

`settings set` and `settings unset` are Change. Show the exact command, the setting and the value or selector, then wait for a yes. `pass-cli update` is Change. Show the current install type, the target track and the command, then wait for a yes. `settings view`, `organization group list`, `organization generate-user-report`, `user info`, `user generate-report`, `support` and the help and version flags are Read and run when the request asks for them.

### Edge Cases and Known Gaps

The docs say only manual installs support `pass-cli update` and release track switching, and Homebrew installs cannot use either. Homebrew installs use `protonpass/tap/pass-cli` while the upgrade command names `proton-pass-cli`, and the docs do not explain the different names, so check the installed formula name before upgrading. `user generate-report` is deprecated in favor of `organization generate-user-report`. The support command has no docs page. Binary help shows settings selectors as optional in usage while docs require one. Reports include member emails and account fields, so do not write report output into a tracked file. `PROTON_PASS_NO_UPDATE_CHECK` set to `1` disables automatic update checks, and `PROTON_PASS_DISABLE_TELEMETRY` disables telemetry per docs.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Install And Auth
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `install-and-auth/settings-updates-and-account.md`

Related references:
- [sign-in-and-session.md](sign-in-and-session.md) covers login, logout and session locks
- [vaults.md](../vaults-and-items/vaults.md) covers the vaults that a default vault setting points to
