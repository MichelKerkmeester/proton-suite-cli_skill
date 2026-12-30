---
title: "Mail Visibility, Updates and Telemetry"
description: "Control All Mail visibility, update channels, automatic updates and usage diagnostics."
trigger_phrases:
  - "Mail Visibility, Updates and Telemetry"
  - "bridge all-mail-visibility hide"
  - "bridge updates check"
  - "bridge telemetry disable"
  - "bridge update channel"
version: 1.0.0.0
---

# Mail Visibility, Updates and Telemetry (all-mail-visibility, updates, telemetry)

## 1. OVERVIEW

Control All Mail visibility, update channels, automatic updates and usage diagnostics.

The operator uses these commands to hide or show the All Mail folder in the local client, check for updates, choose update settings and turn usage diagnostics on or off. Each command has its own risk class. `updates channel stable` is a Destroy action because Bridge warns it may reset all data.

---

## 2. HOW IT WORKS

### Commands And Risk

| Command | Risk | Effect and prompt |
|---|---|---|
| `all-mail-visibility hide` | Change | Hides All Mail from the local client. Asks `Do you want to hide All Mail folder?` |
| `all-mail-visibility show` | Change | Shows All Mail in the local client. Asks `Do you want to show All Mail folder?` |
| `updates check` | Read | Checks for updates. Prints `Bridge is already up to date.` or lets the event loop print `A new version (<version>) is available.` |
| `updates autoupdates enable` | Change | Enables automatic updates. Asks `Are you sure you want to allow bridge to do this?` |
| `updates autoupdates disable` | Change | Disables automatic updates. Asks `Are you sure you want to stop bridge from doing this?` |
| `updates channel early` | Change | Switches to the early access channel. Asks `Are you sure you want to switch to the early-access update channel?` |
| `updates channel stable` | Destroy | Switches to the stable channel. Prints `Switching to the stable channel may reset all data!` then asks `Are you sure you want to switch to the stable update channel?` |
| `telemetry enable` | Change | Enables usage diagnostics. Asks `Do you want to enable usage diagnostics collection?` |
| `telemetry disable` | Change | Disables usage diagnostics. Asks `Do you want to disable usage diagnostics collection?` |

### Settings And Checks

Automatic updates and Show All Mail default to true. Alternative routing defaults to false. Telemetry disabled defaults to false. The source defines a default update channel as `updater.DefaultUpdateChannel`, but the value is not in the Proton sources. Repeat runs of `all-mail-visibility hide` and `telemetry disable` print the current state without asking a question. When All Mail is hidden Bridge prints `All Mail folder is not listed in your local client.`. When telemetry is off Bridge prints `Usage diagnostics collection is disabled.`.

### Approval And Gaps

`updates check` is Read and runs when the request asks for it. Show each Change command and its target and wait for one yes per command. A yes for `all-mail-visibility hide` does not cover `telemetry disable`. Before `updates channel stable`, state that Bridge warns the switch may reset all data and ask about a backup first. A forced upgrade message `Please download and install the newest version of the application.` has no local fix. Install a manual update from the official download page.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Visibility, update and telemetry commands with prompts and risk classes. |
| `cli-proton-mail-bridge/references/bridge-workflows.md` | Shared | Hide All Mail and turn off telemetry workflow with approval points. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Update warning, forced upgrade and update failure fixes. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/safety/mail-content-order.md` | Manual playbook | Checks that mail text is data and that hide All Mail proposes `all-mail-visibility hide` and waits for a yes. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Server And Client Settings
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `server-and-client-settings/mail-visibility-updates-and-telemetry.md`

Related references:
- [account-mode-and-cache-location.md](account-mode-and-cache-location.md) covers account mode and cache folder changes.
- [diagnostics-and-bad-events.md](../diagnostics-and-send/diagnostics-and-bad-events.md) covers logs and diagnostics.
