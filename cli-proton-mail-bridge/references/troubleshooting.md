---
title: Proton Mail Bridge Troubleshooting
description: Symptoms, causes and fixes for Proton Mail Bridge 3.27.3, including every place the documentation and the real tool differ.
trigger_phrases:
  - "proton mail bridge not working"
  - "bridge login failed"
  - "bridge keychain error"
  - "bridge certificate not trusted"
  - "bridge port occupied"
  - "bridge bad event"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Bridge Troubleshooting

Match the symptom to the message from Bridge 3.27.3 source, then apply the fix. Read the documentation differences first because several failed commands come from a guide that does not match the real binary.

---

## 1. OVERVIEW

### Purpose

Resolve Bridge failures with the exact message the source prints and a fix that stays inside the safety rules. When a guide and the source disagree, the source wins and the difference is recorded here.

### When to Use

- Bridge prints an error or a warning in the interactive shell.
- A command copied from a help page fails.
- Sign-in, a port, a certificate or an update does not behave as expected.

### Key Sources

- `internal/frontend/cli/*.go` and `internal/app/app.go`: exact messages and behaviour.
- `README.md`: launcher, keychain, folders and environment variables.
- The Bridge changelog: changes through 3.27.3.

---

## 2. DOCUMENTATION AND REAL TOOL DIFFERENCES

| Topic | Guide or assumption | Real Bridge 3.27.3 |
|---|---|---|
| macOS launch line on the support page | Prints an en dash before `c` in `--cli` | The parser needs two ASCII hyphens. The copied en dash line fails. Type `--cli` |
| Launch screen | README says launch renders the GUI | With `--cli` or `-c` it starts the interactive shell and prints the welcome banner. Omit the flag for the GUI |
| Client settings | README points to the Bridge GUI | In the shell, `info` prints the IMAP and SMTP settings. The output includes the Bridge password, so never capture it |
| Default ports | Many guides state fixed 1143 and 1025 | `types_settings.go` calls `ports.FindFreePortFrom(1143)` for IMAP and `ports.FindFreePortFrom(1025, imapPort)` for SMTP. Both move to the first free port |
| Security default | Some guides assume SSL | `IMAPSSL` and `SMTPSSL` start as false, so `info` shows `STARTTLS` until the operator changes it |
| Password name | Guides may call it the Proton password | `info` prints the Bridge password. It is not the Proton account password |
| Clear aliases | Help says `clear accounts` has aliases `a`, `k` and `keychain` | The source registers those same aliases on `clear everything` too. Type the full subcommand to avoid ambiguity |
| Linux keyring | README names `secret-service` or `pass` and calls gnome-keyring the usable option | Version 3.27.2 added support for the `oo7` keyring service |
| Certificate commands | Help pages may list one set for all systems | `cert status` and `cert install` exist only when `OSSupportCertInstall()` is true. `cert uninstall` exists only on macOS |
| Custom certificate on Windows | `cert status` and `cert install` may look available | With a custom certificate Bridge prints `Windows trust for custom certificates is managed outside Bridge.` Version 3.27.3 added native certificate install for the Bridge certificate |
| Render and profile flags | Help lists renderer flags as Bridge options | `--software-renderer`, `--set-software-renderer` and `--set-hardware-renderer` are ignored by Bridge. They exist for the GUI launcher |
| Hidden flags | Help does not show them | `--no-window`, `--launcher`, `--parent-pid` and `--session-id` are hidden in `internal/app/app.go`. The macOS keychain test flags are deprecated and do nothing |

---

## 3. SIGN-IN AND ACCOUNT PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `No active accounts. Please add account to continue.` | No account is stored | Let the operator run `login` |
| `Cannot login:` plus an API error | Wrong username, wrong password, no network or a plan without Proton Mail | Check the paid plan includes Proton Mail. Let the operator retry carefully. Repeated wrong passwords can lead to human verification |
| `Human Verification requested. Please open the URL below in a browser and press ENTER when the challenge has been completed.` | Proton asked for a browser challenge | The operator opens the URL, completes it and presses Enter in the shell |
| `Cannot login: need two factor code` | The account has two factor on and no code was entered | The operator enters a fresh code from the authenticator app |
| `Cannot login: Security key authentication required but not enabled in server configuration.` | Server feature flag is off for a security key only account | Use a supported account setup or contact Proton support. The source does not give a local bypass |
| `Cannot login: Security key login is required, but no registered keys were provided.` | The account needs a security key with no registered key on the server | Register a security key in the Proton account first |
| `Hardware security keys are not supported in this version of Windows.` | The Windows version cannot use a security key | Update Windows or add an authenticator app as the source message says |
| `Cannot login: need mailbox password` | Two password account without the mailbox password | The operator enters the mailbox password. It is not stored by the agent |
| `User <user> is currently locked. Please wait and try again.` | Account is in the locked state | Wait and try `info` or `list` again |
| `Please login to <user> to get email client configuration.` | Account is signed out | Run `login` with the account |
| `Account <address> is disconnected. Login to continue using this account with email client.` | The session ended or was revoked | Run `login` again for the account |
| `An IMAP login attempt failed for user <name>` | A mail client used wrong credentials or a wrong port | Read fresh settings with `info` as the operator and update the client |
| `An address for <user> was enabled.` or `was disabled.` | Account address list changed on the server | Reconfigure the mail client for the current addresses |
| `Account <user> was added successfully.` is missing | Sign-in stopped at a prompt or an error | Read the last line and handle the matching row in this table |

---

## 4. CONNECTION AND NETWORK PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `Internet connection is not available.` | Bridge lost its connection to Proton | Wait for `Internet connection is available again.` then retry |
| `Bridge cannot connect to the Proton servers. A connection is required to utilize this feature.` | `repair` was run while offline | Restore the connection and run `repair` again after approval |
| `Connection security error: Your network connection to Proton services may be insecure.` | A TLS certificate error to Proton servers | If the operator trusts the network, continue. Otherwise use a trusted network or a VPN. The full message is printed by Bridge |
| Proton is blocked on the network | Direct connection fails | `proxy allow` asks `Are you sure you want to allow bridge to do this?`. It is a Change action |
| `another instance is already running but it could not be raised` | A second Bridge process could not focus the first | Close the running Bridge process and start one instance |
| Emails do not arrive in the mail client | Bridge is not running | Start Bridge. The README says the client syncs only while Bridge runs |

---

## 5. KEYCHAIN AND VAULT PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `Proton Mail Bridge is not able to detect a supported password manager (secret-service or pass). Please install and set up a supported password manager and restart the application.` | Linux has no usable keyring or `pass` setup, or the vault failed to open | Install and unlock Gnome Keyring or set up `pass` or use the `oo7` service added in 3.27.2. Restart Bridge |
| The same password manager message appears after a vault error | The source calls the credentials error message for `ErrVaultCorrupt` and `ErrVaultInsecure` | Check the keychain is unlocked and available. A corrupt vault is wiped according to the startup log. Sign in again after the fix |
| Bridge exits at start with a keychain error | The keychain is locked or denied access | Unlock the OS credential store and allow Bridge access, then start again |
| A script needs the Bridge password | `info` prints the secret | Do not capture `info`. Let the operator read the value. Use the Pass packet `run` or `inject` flow to move a secret without printing it |

---

## 6. PORT AND CERTIFICATE PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `Port <number> is occupied by another process.` | The chosen port is in use | Pick a free port. Ask for a new yes because the target changed |
| `Input <value> is not a valid port number.` | The value is not a number or is outside 0 to 65535 | Enter a number from 0 to 65535 |
| `failed to get new port` | The port prompt ran out of attempts or got an empty value | Run `change imap-port` or `change smtp-port` again |
| Client connects to the wrong port | The default moved to a free port or the port was changed | Operator reads `info` and updates the client |
| `The system does not trust the active Bridge TLS certificate.` | The Bridge certificate is not in the system trust store | Run `cert install` after approval. On Windows a popup asks for permission |
| `Windows trust for custom certificates is managed outside Bridge.` | A custom certificate is set on Windows | Manage trust in Windows. Bridge does not change it |
| `Certificate installation cancelled.` | The OS popup was dismissed | Run `cert install` again when the operator is ready |
| `the Bridge TLS certificate is not installed in the OS keychain` | `cert uninstall` ran with no trusted certificate | Nothing to remove. Check `cert status` first |
| Client still rejects the certificate after install | The client was not restarted or trusts a different store | Restart the client and run `cert status` again. Export the cert with `cert export` if the client needs its own copy. Export is Access |
| Custom certificate imported but not used | The source says a restart is needed | Restart Bridge. The import printed `TLS certificate imported. Restart Bridge to use it.` |

---

## 7. SYNC, BAD EVENT AND UPDATE PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `Internal Error` and `Bridge ran into an internal error and it is not able proceed with <user>.` | A bad event in the local database | The shell lists `bad-event synchronize` and `bad-event logout`. Ask the operator which one, then run it after approval |
| `Error: There was no unresolved bad event.` | `bad-event` ran with nothing pending | Nothing to do |
| `Bridge cannot connect to the Proton servers.` during repair | Offline or Proton unreachable | Restore the connection and retry |
| Mail is slow to appear after `repair` | Repair reloads accounts and re-downloads mail | Wait for the sync messages and check the logs with `log-dir` |
| `Bad event` after `bad-event logout` | The account was logged out on purpose | Sign in again with `login` when ready |
| `Switching to the stable channel may reset all data!` | `updates channel stable` was selected | Treat this as a data loss warning. Ask for explicit approval and a backup first |
| `A new version (<version>) is available.` | An update was found | Let the operator choose when to install. `updates autoupdates disable` stops automatic installs after approval |
| `A new version (<version>) is available but it cannot be installed automatically.` | The update needs a manual install | Install the new version from the official download page |
| `Please download and install the newest version of the application.` | A forced upgrade is required | Install the newest version from the official download page |
| `A new version (<version>) failed to be installed (<error>).` | The update install failed | Check the log folder from `log-dir` and install from the official download page |
| `Bridge is already up to date.` | No update is available | Nothing to do |

---

## 8. DIAGNOSTICS AND LOG PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| Need the log folder | Logs live in the data folder under `logs` | Run `log-dir` and read the path it prints |
| `Starting state check. Note that depending on your message count this may take a while.` | `debug mailbox-state` is running | Wait for `State check finished, see log for more details.` |
| `State check failed : <error>` | The state check could not finish | Read the error and the log folder from `log-dir` |
| Missing messages are found | The debug check offers a download | Bridge warns the messages are stored unencrypted on disk. Get a yes before you answer yes to `Would you like to proceed?` |
| Logs hold readable mail | `--log-imap` or `--log-smtp` was enabled | Treat the logs as secrets. Restart Bridge without those flags after the task |
| `Failed to determine location of log files` | The logs path could not be resolved | Check the folder table in `install-and-auth.md` and the OS permissions |

---

## 9. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): exact messages, commands and risk classes.
- [`install-and-auth.md`](./install-and-auth.md): keychain requirement, folders and stored files.
- [`bridge-workflows.md`](./bridge-workflows.md): repair, certificate and reset tasks.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
