---
title: Proton Drive CLI Troubleshooting
description: Symptom, cause and fix for common Proton Drive CLI faults, plus every difference found between the help, README and source.
trigger_phrases:
  - "proton drive error"
  - "proton drive login fails"
  - "proton drive conflict prompt"
  - "proton drive illegal instruction"
  - "proton drive delete fails"
  - "proton drive docs and sheets"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Drive CLI Troubleshooting

Use this page when a `proton-drive` command fails, hangs or behaves differently from the documentation.

---

## 1. OVERVIEW

### Purpose

This guide pairs each fault with its cause and a fix drawn from the 0.9.0 help, the README, the changelog and the CLI source. It also records each place where those sources disagree.

### When to Use

- A command exits 1 or 2.
- A script stops at a prompt.
- Sign-in or install fails.
- The tool rejects a flag or a path.
- The documentation describes behavior the help does not show.

### Core Principle

Trust the installed binary's help and its real output first. Note any mismatch in this page before relying on a documented flag.

### Boundaries

- **In scope**: faults, exit codes, source differences and safe recovery.
- **Out of scope**: full command syntax in [`command-reference.md`](./command-reference.md) and task steps in [`drive-workflows.md`](./drive-workflows.md).

### Key Sources

- `proton-drive --help` 0.9.0: command help, allowed values and path notes.
- `cli/src/cli/` and `cli/src/commands/takeout/`: exit codes, errors, prompts, path rules and takeout behavior.
- `README.md` and `CHANGELOG.md`: documented options, environment and history.

---

## 2. COMMON FAULTS

| Symptom | Cause | Fix |
|---|---|---|
| `You need to login first` and exit 1 | No valid session, or the session store was cleared. | Run `proton-drive auth login`. The operator completes the browser step. Check `auth logout` did not clear the session or store. |
| A script stops at a conflict question | `filesystem upload`, `filesystem download`, `photo upload` or `photo download` prompts unless a strategy option is set. | Set `-f` and `-d` on `filesystem` transfers. Set `-c` on `photo` transfers. Use `rename` or `skip` when no local or remote item may be lost. |
| A local file disappeared after download | `filesystem download -f remove`, `filesystem download -d remove` or `photo download -c remove` deletes the local file or folder and downloads the remote copy. | Restore the local file from a backup if one exists. Use `rename` or `merge` next time. Treat `remove` as Destroy. |
| A remote item appeared in trash after upload | `filesystem upload -f replace` or `-d replace` trashes the remote file or folder and uploads the local copy. | Restore it from `/trash` with `filesystem restore`. Use `rename` or `merge` next time. |
| `filesystem delete` does not remove an active item | The help says delete permanently deletes trashed items only. | Run `filesystem trash` first, then `filesystem delete` on the trashed path. |
| `/photos-trash` still has items after `filesystem empty-trash` | The help says empty-trash acts on `/trash` only and does not affect `/photos-trash`. The operation is asynchronous too. | No command in this CLI empties `/photos-trash`. Do not claim it was emptied. |
| `filesystem empty-trash` returns before trash is empty | The help says the operation is asynchronous. | Wait and check `filesystem list /trash` before reporting completion. |
| `Browsing trashed folders is not supported` | The path source rejects a `/trash` path with more than one segment below it. | List `/trash` with `filesystem list /trash` and target the top-level trashed item by name or UID. |
| `Operation across Drive and Photos is not supported` | One command listed source paths from different top-level sections. The check compares sections, so `/my-files` with `/devices` fails too. | Run one command per top-level section. |
| `Node not found` or a name fails to resolve | The name cannot be decrypted, conflicts with another node or is missing. | Use the node UID in the path. Escape `/` in a name as `\/`. |
| Download or takeout skips a Proton doc or sheet | The help says download skips Proton Docs and Sheets. Takeout does not support them. | This is expected. The CLI does not export Docs or Sheets. |
| Takeout exits 1 after writing files | One or more items failed. The source throws after writing manifests with the failed count. | Read each section `manifest.json` and its `errors` list. Fix the cause and run takeout again. Existing files are skipped and recorded. |
| Takeout says `Section "revisions" also requires "my-files" or "devices"` | `revisions` is a modifier, not a standalone section. | Add `-i my-files` or `-i devices`. |
| Takeout says `Select what to export with --include` | No section was selected. The help says nothing is exported without at least one section. | Add at least one `-i` value: `my-files`, `devices` or `photos`. |
| Linux x64 build crashes at startup with `Illegal instruction` | The default `linux/x64` build uses AVX2, which some NAS and embedded CPUs lack. | Download and install the `linux/x64-baseline` build instead. |
| Sign-in opens no browser on a headless host or over SSH | The source browser helper fails silently when no GUI is available and only opens `http` or `https` URLs. | Run on a machine with a browser or use the different-device sign-in the help mentions. The Proton sources do not document a full headless sign-in flow. |
| A script opens the `proton-drive> ` prompt | `proton-drive` ran without a command, which starts the interactive shell. | Pass a full command in scripts. |
| Shell says `Unclosed quote in command line` | The interactive parser found an unclosed single or double quote. | Close the quote. In double quotes `\"` and `\\` are escapes. Single quotes are literal. |
| A short command name fails | Short names only work when the group and command prefix are unique. Ambiguous or unknown names print usage. | Use the full group and command name in scripts. |
| Command fails with `Command not found` | The group or command prefix did not match. | Run `proton-drive help` and check the exact spelling. |
| `--verbose` seems to print versions | Top-level `-v` prints versions. Command-level `-v` enables verbose logs. | Put the command before `-v`, as in `proton-drive filesystem list -v /my-files`. |

---

## 3. EXIT CODES

| Code | Source behavior |
|---|---|
| `0` | Success. |
| `1` | One-shot recoverable or fatal error. This includes command not found, invalid arguments, `You need to login first`, SDK errors, validation errors and takeout with failed items. |
| `2` | `ExitError` in the one-shot runner. Not expected from a normal command. |
| `130` | Ctrl+C at the hidden password prompt. |

---

## 4. DIFFERENCES BETWEEN DOCUMENTATION AND TOOL

| Source | What it says | What the binary or source shows |
|---|---|---|
| README timestamps section | `filesystem download` and `photo download` accept `--preserve=timestamps`. | The 0.9.0 binary help for both commands does not list `--preserve` in the synopsis or options. Test it with the installed build's `--help` before relying on it. |
| `photo download --help` conflict warning | The warning says choosing `replace` or `skip` keeps only one image. | The allowed values are `rename`, `remove` and `skip`. There is no `replace` value. Use `rename` to keep every image. |
| `sharing set-url --help` role text | The option text says "Role of the users to invite". | The command creates or updates a public link. The values are `viewer` and `editor`, so the text is about the link role. |
| CHANGELOG 0.7.0 and command help | The changelog says the public link was renamed to URL access. | The command help still calls it a public link and uses `set-url` and `remove-url`. Both terms name the same link. |
| README environment table | `PROTON_DRIVE_CREDENTIALS_STORE` lists `keychain` and `pass`. | The storage table also lists `unsafe_file`, which writes plaintext `auth-session.json`. The README marks it for testing only. Do not use it. |
| README says "no password on the command line" for sign-in | Sign-in uses the browser. | `sharing set-url` has a `--password PASSWORD` option for a shared link password. That is not an account login password, but it still lands in shell history and the process list. |
| `auth login --help` says a different device can sign in | The browser helper fails silently when no GUI is available. | The source does not show a printed URL or a headless flow. Run with a browser when possible. |
| `cli/src/cli/help.ts` comment example | A code comment shows `filesystem upload` with `-c STRATEGY` and values `merge`, `keep-both`, `replace`, `skip`. | The 0.9.0 binary help uses `-f` and `-d` with `create-new-revision`, `rename`, `replace`, `skip` for files and `merge`, `rename`, `replace`, `skip` for folders. Follow the binary help. |

---

## 5. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): every command, flag and risk class.
- [`install-and-auth.md`](./install-and-auth.md): install, checksum and sign-in.
- [`drive-workflows.md`](./drive-workflows.md): complete tasks with checks.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared secret and risk rules.
