---
title: Proton Pass Troubleshooting
description: Symptoms, causes and fixes for pass-cli problems plus every difference found between the docs and binary help 2.8.2.
trigger_phrases:
  - "proton pass error"
  - "pass-cli error"
  - "proton pass not working"
  - "proton pass docs differ"
  - "proton pass keyring error"
  - "pass-cli flags differ"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Pass Troubleshooting

Use this file when a command fails or when the docs disagree with the real tool. Every difference below was checked against binary help 2.8.2 and the docs.

---

## 1. OVERVIEW

### Purpose

Lists symptoms, causes and fixes for common `pass-cli` problems. It also records every place where the online documentation and binary help 2.8.2 differ and every place where the docs disagree with each other.

### When to Use

- A command or flag from the docs fails or is rejected.
- Sign-in fails, a keyring error appears or a session is locked.
- A secret reference does not resolve.
- An agent command is rejected for a missing reason or permission.
- SSH agent keys do not load or keep coming back.

### Boundaries

- **In scope**: error diagnosis and documentation differences.
- **Out of scope**: full flag listings belong in [command-reference.md](./command-reference.md). Install steps and environment variables belong in [install-and-auth.md](./install-and-auth.md). Task steps belong in [pass-workflows.md](./pass-workflows.md).

### Key Sources

- `pass-cli --help` 2.8.2: the truth for commands, flags and defaults.
- The Proton Pass CLI documentation: online documentation pages compared against help.
- `CHANGELOG.md` in the Proton repository: release history and behavior changes.
- `help/troubleshoot.md`, `get-started/configuration.md` and `commands/session.md` in the Proton docs: documented fixes.

---

## 2. DOCUMENTATION AND BINARY DIFFERENCES

The table shows what a reader sees when following the docs and what binary help 2.8.2 actually does.

| Symptom | Cause | Fix |
|---|---|---|
| Login with the documented `--personal-access-token` flag fails. | Binary help lists only `--pat <PAT>`. The docs show `--personal-access-token` in `login.md` and `configuration.md`. | Set `PROTON_PASS_PERSONAL_ACCESS_TOKEN` and run `pass-cli login`. `--pat <PAT>` works too, but it leaves the token in shell history. |
| `invite accept --invite-token TOKEN` or `invite reject --invite-token TOKEN` fails. | Binary help takes a positional `<INVITE_ID>` and has no `--invite-token` flag. The docs show the flag. | Use `pass-cli invite accept <INVITE_ID>` and `pass-cli invite reject <INVITE_ID>`. |
| SSH agent keys refresh every 30 seconds instead of hourly. | Binary help sets `--refresh-interval` default to 30 seconds for `ssh-agent start` and `ssh-agent daemon start`. The docs text and sample output say one hour and 3600 seconds. | Use the binary default of 30 or pass an explicit `--refresh-interval`. |
| `pass-cli pat` is rejected. | The docs say `pat` is a shorthand for `personal-access-token`. Binary help 2.8.2 lists only `personal-access-token`. | Use `pass-cli personal-access-token`. |
| `--pat-id` or `--pat-name` is rejected. | The docs name these aliases for `pat renew` and `pat access`. Binary help lists only `--personal-access-token-id` and `--personal-access-token-name`. | Use the long names `--personal-access-token-id` and `--personal-access-token-name`. |
| `item get`, `item read` or `item show` may not work. | The docs disagree on the aliases. `contents/view.md` says `get` and `read`. `item.md` heading says `get` and `show` while its prose says `get` and `read`. Binary help lists only `item view`. | Use `pass-cli item view`. |
| An agent example with `--item-name` or `pass-cli agent item view` fails. | `agent.md` uses `--item-name` and a command prefix `agent` before `item view`. Binary help has `--item-title` and no `agent item` subcommand. | Use `pass-cli item view --vault-name "Work" --item-title "Example" --field password`. |
| `item list --show-secrets` is missing from the docs page. | Binary help 2.8.2 includes `--show-secrets` and changelog 2.0.3 added it. The docs item page omits it. | Use it only with `--output json` and never in an agent session. It prints secrets. |
| `item attachment download` fails for missing output. | The docs example omits `--output`. Binary help requires `--output <OUTPUT>` as well as `--share-id`, `--item-id` and `--attachment-id`. | Pass `--output` with a local path. |
| `pass-cli info --output json` is missing from the docs page. | Binary help has `-o, --output <OUTPUT>` with `human` and `json`. Changelog 1.3.5 added JSON output. `info.md` says the command takes no arguments and omits the flag. | Use `pass-cli info --output json`. |
| `share list --only-items` or `--only-vaults` is missing from the docs page. | Binary help has both flags with default `false` and values `true` and `false`. The docs share page lists only `--output`. | Use the flags as binary help shows. |
| `password generate random` length differs from the docs. | The docs say the default varies. Binary help gives `--length` default `16`. | Pass `--length` explicitly when the size matters. |
| `password generate random --output json` or `passphrase --output json` is rejected per the docs page. | Binary help has `--output <OUTPUT>` default `human` on both. The docs page omits it. | Use `--output` as binary help shows. |
| `password generate passphrase --separator` values are unclear. | The docs call the flag a character separator. Binary help lists values `hyphens`, `spaces`, `periods`, `commas`, `underscores`, `numbers`, `numbers-and-symbols`. | Use one of the listed values. |
| `pass-cli completions bash` fails or is not found. | The installation guide shows `pass-cli completions <shell>` for bash, zsh and fish. Binary help 2.8.2 does not list a `completions` command. Changelog 1.6.0 mentions CLI flag completion. | Check `pass-cli --help` on the installed version. Do not rely on the command until installed help lists it. |
| `pass-cli totp generate` and `pass-cli support` have no docs page. | Binary help 2.8.2 lists both top-level commands. The docs have no pages for them. | Use binary help as the flag source. `totp generate` takes a secret or URI on the command line, so treat it as Access. |
| Commands that docs say need one vault selector are accepted without one. | Docs say provide exactly one of `--share-id` or `--vault-name` for many commands. Binary help 2.8.2 shows both flags as optional in its `Usage` line. A default vault setting also exists. | Choose `--share-id` or `--vault-name` explicitly in scripts. Test omission on the installed version before you rely on it. |
| `agent renew` output format is unclear. | The docs say `json` is the default and `human` prints only the token. Binary help lists `--output` values `human` and `json` and gives no default. | Pass `--output json` or `--output human` explicitly. |
| `item update` rules for time fields conflict. | The docs say item update cannot change time or TOTP fields. Changelog 2.2.2 says timestamp fields can be updated. Binary help lists only `--field` and `--field-type` values `text`, `hidden` and `totp`. | Test the exact field on the installed version. Do not promise timestamp updates. |
| `--generate-password="16,true,true"` may not match the named format. | Binary help says the settings format is `length,uppercase,symbols`. One docs example uses `"20,uppercase,symbols"` and another section uses `"16,true,true"`. | Leave the settings out, or create the password with `password generate random` and its named flags. |
| `pass-cli vault members` fails. | Two examples in `vault.md` use the plural `vault members`. Binary help has `vault member list`, `vault member update` and `vault member remove`. | Use `pass-cli vault member list`. |
| Secret field matching seems case-insensitive then case-sensitive. | The secret references page says custom field matching is case-insensitive in one section and field names are case-sensitive in another. | Use the exact stored spelling. Add `SectionName.fieldname` when sections contain duplicate field names. |
| Windows `--socket-path` behavior is unclear. | Docs say the Windows agent always listens on the well-known named pipe `\\.\pipe\openssh-ssh-agent` regardless of `--socket-path`. Binary help describes `--socket-path` as the named pipe identifier on Windows. | Test on Windows before using a custom pipe path. The well-known pipe is the safer default from the docs. |
| Homebrew install and upgrade command names differ. | The installation guide installs `protonpass/tap/pass-cli` and upgrades `proton-pass-cli`. The docs do not explain the difference. | Check the installed formula name in Homebrew before you upgrade. |

---

## 3. INSTALL, LOGIN AND KEYRING SYMPTOMS

| Symptom | Cause | Fix |
|---|---|---|
| `pass-cli: command not found`. | The binary is not in `PATH` or the install failed. | Find the install directory. Add it to `PATH` or rerun the install script. Confirm with `pass-cli --version`. |
| `error creating client features. It cannot get the encryption key for the database`. | No secure keyring is reachable. This happens in containers and some headless sessions. | Run `pass-cli logout --force`. Set `PROTON_PASS_KEY_PROVIDER=fs`. Sign in again. The docs warn that `fs` stores the key on disk beside encrypted data. |
| Linux error `NoStorageAccess` or a D-Bus error. | `PROTON_PASS_LINUX_KEYRING=dbus` is set and the Secret Service is unavailable or locked. | Unlock the desktop keyring. Or unset `PROTON_PASS_LINUX_KEYRING` to return to the kernel keyring. Or use the `fs` provider with logout first. |
| Keyring works but secrets disappear after Linux reboot. | The default Linux kernel keyring clears secrets on reboot. | Set `PROTON_PASS_LINUX_KEYRING=dbus` with a working Secret Service or use another key provider after logout. |
| `pass-cli info` reports that authentication is required. | Not signed in or the session expired. | Let the operator sign in with `pass-cli login`. PAT and agent sessions last 2 hours per docs. |
| PAT or agent login fails. | Token expired, revoked or wrong format. The help says format `pst_<token>::<key>`. | Create or renew the token as the operator. Store the new token. Sign in with the documented environment variable. |
| Extra password prompt rejects three times. | Wrong Proton Pass extra password. The docs allow three attempts before logout. | The operator checks the password and signs in again. Use `PROTON_PASS_EXTRA_PASSWORD` or `PROTON_PASS_EXTRA_PASSWORD_FILE` only if the operator chooses to set them. |
| Windows PowerShell blocks `install.ps1`. | Script execution policy is restricted. | The operator checks `Get-ExecutionPolicy`. If policy blocks the signed script, the docs show `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine`, then restore the old value after install. |
| Hash does not match `versions.json`. | Wrong file, wrong architecture or corrupt download. | Download the file for the matching platform and architecture again. Compare the SHA-256 hash. Do not run a mismatched file. |

---

## 4. SESSION AND AGENT SYMPTOMS

| Symptom | Cause | Fix |
|---|---|---|
| `session create-lock` fails on a PAT or agent session. | Docs say PAT and agent sessions cannot use a session lock. | Use a standard user session or skip the lock. |
| The session lock code is forgotten. | The docs say the lock code is not stored and the lock does not expire on its own. | Run `pass-cli logout --force` and sign in again. This is the documented way out. |
| An agent command fails because the reason is missing. | Audited commands require `PROTON_PASS_AGENT_REASON`. The docs list `item view`, `item create`, `item update`, `item trash`, `item untrash`, `item move` and `vault update`. | Set `PROTON_PASS_AGENT_REASON` to a non-empty value of at most 300 characters. |
| An agent cannot create or edit items. | The agent has the `viewer` role. | Keep `viewer` for read work. Ask the operator to grant `editor` or `manager` only when the task needs it. |
| An agent sees the wrong account or session. | The agent shares the default session directory. | Use a separate `PROTON_PASS_SESSION_DIR` for each agent as the docs recommend. |
| `agent monitor` rejects a call without a name. | You are logged in as a user account. The name is required in that case. | Pass the agent name: `pass-cli agent monitor my-agent`. When logged in as the agent, the docs say the name can be omitted. |
| Audit entries are missing for a command. | The docs define audit requirements only for the listed commands. They do not say whether `run` and `inject` create entries. | Check `agent monitor` for the list. Do not promise an audit entry for `run` or `inject`. |
| An agent token or PAT is exposed in chat or a log. | The value was pasted or printed. | Tell the operator. Recommend revoking or renewing the token with `agent renew` or `personal-access-token renew`. Store the new value only in the operator environment. |
| `logout` fails because remote logout does not complete. | Network or server problem. | Use `pass-cli logout --force` for local cleanup. Warn that the docs say the session stays listed in active sessions. |

---

## 5. SECRET REFERENCE AND INJECT SYMPTOMS

| Symptom | Cause | Fix |
|---|---|---|
| `Invalid reference format` or `Secret reference requires a field name`. | The reference is missing vault, item or field, or has a trailing slash. | Use `pass://vault/item/field`. Check with the examples in `secret-references.md`. |
| `Field not found`. | Wrong field spelling or wrong section. Field names are case-sensitive in one docs section and custom matching is case-insensitive in another. | Use the exact stored name. For sectioned items use `SectionName.fieldname`. |
| The wrong vault or item is used. | Names are duplicated. The docs say one match is used and order is not guaranteed. | Use the `SHARE_ID` and item ID instead of names. |
| A TOTP reference prints a six digit code instead of the secret string. | TOTP fields resolve to the current code by default. | Add `?totp=uri` to get the raw `otpauth://` URI. A text or hidden field ignores the parameter. |
| `inject` leaves `{{ pass://... }}` unchanged. | The reference is not wrapped in double braces or the field is missing. | Wrap it as `{{ pass://vault/item/field }}`. Only wrapped references are processed. |
| `inject` refuses to overwrite the output file. | The output file exists and `--force` is not set. | Ask the operator for a yes on that exact path, then rerun with `--force`. |
| `inject` output has unexpected permissions. | `--file-mode` only applies with `--out-file` on Unix and defaults to `0600`. | Pass `--out-file` and set `--file-mode` at or below `777`. |
| `run` shows a secret in output. | Child output exposed it or `--no-masking` was set. | Remove `--no-masking`. If a secret reached the conversation, say so and recommend rotating it. |
| A `.env` file value disappears. | Older versions had a bug with non-reference values. Changelog 1.7.0 fixed it. | Update to 2.8.2 if the installed version is older. |

---

## 6. ITEM, VAULT, SHARE AND SSH SYMPTOMS

| Symptom | Cause | Fix |
|---|---|---|
| Commands fail after the default vault was deleted or access was revoked. | The configured default vault is gone. | Set a new default with `settings set default-vault` or pass `--share-id` or `--vault-name`. |
| A folder operation says the folder is not found. | Folder IDs are scoped to one vault and are case-sensitive per docs. | Run `folder list` against the same vault and use the exact ID. |
| `item move` fails with a destination error. | No destination was given or more than one conflicting destination was given. | Choose one of `--to-share-id`, `--to-vault-name`, `--to-folder-id` or `--to-share-root`. Use a folder in the same vault. |
| A moved item has a new ID. | Docs say cross-vault moves create the item in the new vault and remove it from the old vault. Item IDs are scoped to a vault. | Capture the printed new ID and use it for later commands against the destination vault. |
| `vault share` or `item share` rejects the recipient. | The docs say choose one of email, `--group-id` or `--group-name`. | Pass exactly one recipient. For groups, the docs say organization admins can list groups with `pass-cli organization group list`. |
| A pending invite is not visible. | Wrong account, wrong email or already processed. | Check `pass-cli invite list`. Use the ID with `pass-cli invite accept <INVITE_ID>`. Confirm access with `pass-cli share list`. |
| `ssh-agent debug` says the key is encrypted but no passphrase was found. | The imported SSH key needs a passphrase and no hidden custom field holds it. | Import with `--password` and store the passphrase in a hidden field named `Password` or `Passphrase` per docs. Or import an unlocked copy and delete that copy after. |
| `ssh-agent` keys reappear after `ssh-add -D`. | The docs say the agent refreshes keys from Proton Pass on its interval and re-adds them. | Use `pass-cli ssh-agent load` into your existing SSH agent if you need removals to stick. |
| `ssh-copy-id` fails before the password prompt. | The SSH agent holds many keys and the server limits attempts. | The docs show `ssh-copy-id -o PreferredAuthentications=password -o PubkeyAuthentication=no`. |
| The SSH agent fails after a session lock. | Docs say `ssh-agent` does not refresh keys or create items from `ssh-add` while a session has a lock. | Unlock the session or remove the lock before relying on the agent. |
| `update` does not work. | The install came from Homebrew or another package manager. Docs say updates and track switching only work for manual installs. | Use the package manager to update. |

---

## 7. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): every command, flag and risk class.
- [`install-and-auth.md`](./install-and-auth.md): install, checksum, sign-in, storage and environment variables.
- [`pass-workflows.md`](./pass-workflows.md): task steps with approval points and checks.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): secret handling and risk classes.
- [`SKILL.md`](../SKILL.md): packet rules and quick reference.
