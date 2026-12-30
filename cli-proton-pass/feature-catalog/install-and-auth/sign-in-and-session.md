---
title: "Sign-in and session lock"
description: "Sign in to the Proton Pass CLI, check session information, sign out and lock or unlock the session."
trigger_phrases:
  - "Sign-in and session lock"
  - "proton pass login"
  - "pass-cli login"
  - "proton pass session lock"
version: 1.0.0.0
---

# Sign-in and session lock (pass-cli login / logout / info / session)

## 1. OVERVIEW

Sign in to the Proton Pass CLI, check session information, sign out and lock or unlock the session.

The operator signs in through a browser flow or with a personal access token in an environment variable. The session commands then show session state, sign out or add and remove a local lock that asks for a lock code. The agent never asks for, types or stores a password, 2FA code, recovery phrase or token.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli login` is Access. Without `--pat` it uses web login per help and prints a URL. The operator opens the URL and completes the flow in a browser. The docs say web login supports SSO, two-factor authentication and hardware security keys. For a Proton Pass extra password the docs give three routes: `PROTON_PASS_EXTRA_PASSWORD`, `PROTON_PASS_EXTRA_PASSWORD_FILE` or an interactive prompt, with three attempts before logout. `--pat <PAT>` takes a token in the form `pst_<token>::<key>`, and the docs also document `PROTON_PASS_PERSONAL_ACCESS_TOKEN` through the environment. `pass-cli logout` is Access and ends the session and removes local session data. `--force` continues local cleanup when remote logout fails, and the docs warn that a forced logout leaves the session listed on the account active sessions page. `pass-cli info` is Read. It accepts `-o, --output` of `human` or `json` and shows session information, including account fields per docs. `pass-cli session create-lock` is Change. It accepts `--idle-timeout` default `300` with minimum `30` and maximum `900` seconds, and creates a session lock with a lock code typed at the prompt. `pass-cli session lock` is Change and locks the session now, and requires an existing lock. `pass-cli session unlock` is Change and unlocks with the lock code typed at the prompt. `pass-cli session remove-lock` is Change and removes the session lock, prompting for the current lock code.

### Approval Points

`login` and `logout` are Access. Show which account or session changes and wait for a yes. The operator runs the browser flow and types every secret at the prompt. `session create-lock`, `session lock`, `session unlock` and `session remove-lock` are Change. Show the exact command, the idle timeout for a new lock and that the lock code is typed at the prompt, then wait for a yes. `info` is Read and runs when the request asks for it.

### Edge Cases and Known Gaps

The docs show a `--personal-access-token` flag, but binary help 2.8.2 lists only `--pat <PAT>`. Prefer `PROTON_PASS_PERSONAL_ACCESS_TOKEN` because `--pat` leaves the token in shell history and the process list. The docs say personal access token and agent sessions last 2 hours and cannot use a session lock. The troubleshooting guide says a forgotten lock code cannot be recovered because the code is not stored and the lock does not expire, and the documented way out is `pass-cli logout --force` followed by signing in again. A logout that fails because remote logout does not complete is handled with `pass-cli logout --force`, with the warning that the session stays listed in active sessions. If sign-in fails or an extra password prompt appears, the operator handles it and the agent does not type the secret.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Login, logout, info and session commands, flags and risk classes |
| `cli-proton-pass/references/install-and-auth.md` | Shared | Sign-in routes, token summary, session directories and sign-out |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 1 install and sign-in steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Login, extra password, lock and logout symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `INSTALL_AUTH` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access and Change risk classes, secret handling and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/sign-in-on-new-laptop.md` | Manual playbook | Checks routing and the Access approval point for sign-in |
| `cli-proton-pass/manual-testing-playbook/routing-recall/keyring-error-on-container.md` | Manual playbook | Checks routing and the Access approval point for keyring recovery |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Install And Auth
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `install-and-auth/sign-in-and-session.md`

Related references:
- [settings-updates-and-account.md](settings-updates-and-account.md) covers settings, updates and account reports
- [ssh-keys-and-agent.md](../ssh-keys/ssh-keys-and-agent.md) covers SSH agent behavior that depends on session lock state
