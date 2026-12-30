---
title: "Help, Version and Options"
description: "Shows the tool help and versions and explains the global options, short names and interactive shell."
trigger_phrases:
  - "Help, Version and Options"
  - "proton-drive help"
  - "proton-drive version"
  - "proton drive cli options"
version: 1.0.1.0
---

# Help, Version and Options (proton-drive help / version)

## 1. OVERVIEW

Shows the tool help and versions and explains the global options, short names and interactive shell.

The operator uses this surface to learn the command list, confirm the installed CLI and SDK versions and check how a command parses paths and flags before any account command runs.

---

## 2. HOW IT WORKS

### What the user gets

`proton-drive help`, `proton-drive --help` and `proton-drive -h` print the usage list. `proton-drive version`, `proton-drive --version` and `proton-drive -v` print the CLI and SDK versions. The version command may fetch the latest version manifest with a five second timeout and print a newer version notice and the download page when one exists. `proton-drive <command> --help` and `proton-drive <command> -h` print the usage, options and path help for that command.

The general options are `-h` or `--help` for extended help, `-j` or `--json` for JSON output and `-v` or `--verbose` for verbose logs. The top-level `-v` prints versions while the command-level `-v` enables verbose logs. Put the command first for verbose output, as in `proton-drive filesystem list -v /my-files`.

Any unique prefix of the group and command name works. The binary help gives `filesystem upload` as `fs up` and `sharing invite` as `s inv` and special-cases `fs` as `filesystem`. Ambiguous or unknown short names print usage and exit 1. Scripts should use full names.

Running `proton-drive` with no arguments starts the `proton-drive> ` interactive shell. It keeps prompt history of the last 1000 entries. Single quotes are literal. Double quotes allow `\"` and `\\` escapes. An unclosed quote gives the recoverable error `Unclosed quote in command line`. Type `exit` or `quit` or press Ctrl+D to leave. Ctrl-Z and `fg` resume the prompt.

### Commands and risk

| Command | Risk | Notes |
|---|---|---|
| `proton-drive help`, `--help`, `-h` | Read | Prints the usage list. |
| `proton-drive version`, `--version`, `-v` | Read | Prints CLI and SDK versions. |
| `proton-drive <command> --help`, `<command> -h` | Read | Prints command usage, options and path help. |

### Approval point

All commands in this feature are Read. They run when the request asks for them and need no yes. No account is needed for help and version output.

### Known gaps

Short names fail when the group and command prefix are not unique. Top-level `-v` and command-level `-v` differ by position. A script that calls `proton-drive` without a command opens the interactive prompt. Exit codes are 0 for success, 1 for a one-shot recoverable or fatal error, 2 for an unexpected `ExitError` and 130 after Ctrl+C at the hidden password prompt.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-drive/references/command-reference.md` | Shared | Top-level help, version, general options, short names, exit codes and interactive shell |
| `cli-proton-drive/references/troubleshooting.md` | Shared | Faults for short names, `-v` position and the interactive prompt |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes that classify help and version as Read |
| `cli-proton-drive/ROUTER.md` | Handler | Selects the command lookup and troubleshooting references |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-drive/manual-testing-playbook/intent-routing/upload-conflict-lookup.md` | Manual playbook | Routes a command lookup and checks the proposed command and approval point |
| `scripts/check-structure.py` | Automated test | Checks that packets, routers and local links agree |

---

## 4. SOURCE METADATA

- Group: Discovery and Session
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `discovery-and-session/help-version-and-options.md`

Related references:
- [install-sign-in-and-sign-out.md](install-sign-in-and-sign-out.md) - install, sign-in and sign-out
- [../filesystem/browse-and-organize.md](../filesystem/browse-and-organize.md) - Drive paths and filesystem commands
