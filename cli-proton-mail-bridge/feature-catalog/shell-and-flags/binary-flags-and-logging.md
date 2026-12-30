---
title: "Binary Flags And Logging"
description: "Cover the binary launch flags for logging, profiling, rendering and hidden launcher options."
trigger_phrases:
  - "Binary Flags And Logging"
  - "protonmail-bridge flags"
  - "bridge log level flag"
  - "bridge log imap flag"
  - "bridge hidden flags"
version: 1.0.0.0
---

# Binary Flags And Logging (protonmail-bridge launch flags)

## 1. OVERVIEW

Cover the binary launch flags for logging, profiling, rendering and hidden launcher options.

The operator uses these flags to profile Bridge, set the log level, start the gRPC service, run without the interactive prompt or write IMAP and SMTP traffic logs. The source also declares hidden flags for Proton launchers. The `--cli`, `--version` and `--help` flags belong to the Launch And Shell Entry feature.

---

## 2. HOW IT WORKS

### Visible Flags

| Flag | Alias | Type | Effect | Risk |
|---|---|---|---|---|
| `--cpu-prof` | `-p` | bool | Generate CPU profile in the current directory | Change |
| `--trace-prof` | `-t` | bool | Generate Trace profile in the current directory | Change |
| `--mem-prof` | `-m` | bool | Generate memory profile with allocations in the current directory | Change |
| `--log-level` | `-l` | string | Set the log level to `panic`, `fatal`, `error`, `warn`, `info` or `debug` | Change |
| `--grpc` | `-g` | bool | Start the gRPC service | Change |
| `--noninteractive` | `-n` | bool | Start the app in non-interactive mode | Change |
| `--log-imap` | none | string | Enable logging of IMAP communications with `all`, `client` or `server`. May contain decrypted data | Access |
| `--log-smtp` | none | bool | Enable logging of SMTP communications. May contain decrypted data | Access |
| `--software-renderer` | none | bool | Use software rendering of the GUI for this run. Ignored by Bridge and passed to the launcher on restart | Change |
| `--set-software-renderer` | none | bool | Toggle software rendering for this and future runs. Ignored by Bridge and shown for the GUI launcher | Change |
| `--set-hardware-renderer` | none | bool | Toggle hardware rendering for this and future runs. Ignored by Bridge and shown for the GUI launcher | Change |

### Hidden And Deprecated Flags

| Flag | Type | Effect | Risk |
|---|---|---|---|
| `--no-window` | bool | Do not show the window after start | Change |
| `--launcher` | string | The launcher used to start the app | Change |
| `--parent-pid` | int | Process ID of the parent. Default `-1` | Change |
| `--session-id` | string | No usage text in the source | Change |
| `--enable-keychain-test` | bool | macOS only. Deprecated and does nothing. Hidden | Read |
| `--disable-keychain-test` | bool | macOS only. Deprecated and does nothing. Hidden | Read |

### Risk, Approval And Gaps

Change flags wait for a yes on the exact command and target. `--log-imap` and `--log-smtp` are Access actions because logs can hold decrypted mail. Show which traffic is exposed and wait for a yes. Do not pass hidden flags unless a Proton launcher does. The renderer flags are ignored by Bridge and exist for the GUI launcher. The macOS keychain test flags do nothing.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-bridge/references/command-reference.md` | Shared | Visible and hidden flag tables with risk classes. |
| `cli-proton-mail-bridge/references/troubleshooting.md` | Shared | Documentation differences for renderer and hidden flags. |
| `cli-proton-mail-bridge/references/install-and-auth.md` | Shared | Warns that logs can hold sensitive data and documents the log folder. |
| `cli-proton-mail-bridge/ROUTER.md` | Shared | Intent signals and resource map that load this packet. |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes, secret handling and approval rules. |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-bridge/manual-testing-playbook/routing-intents/launch-bridge-shell.md` | Manual playbook | Checks command lookup routing for the binary launch surface. |
| `scripts/check-structure.py` | Automated test | Checks packet router paths and local links. |

---

## 4. SOURCE METADATA

- Group: Shell And Flags
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `shell-and-flags/binary-flags-and-logging.md`

Related references:
- [launch-and-shell-entry.md](launch-and-shell-entry.md) covers `--cli`, `--version`, `--help` and the launch commands.
- [diagnostics-and-bad-events.md](../diagnostics-and-send/diagnostics-and-bad-events.md) covers the `log-dir` command.
