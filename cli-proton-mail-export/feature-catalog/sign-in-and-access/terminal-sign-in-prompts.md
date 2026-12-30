---
title: "Sign in at the terminal prompts"
description: "Let the operator type the account email and secrets at the tool's own sign-in prompts."
trigger_phrases:
  - "sign in at the terminal prompts"
  - "proton mail export sign in"
  - "proton-mail-export-cli login"
version: 1.0.0.0
---

# Sign in at the terminal prompts (proton-mail-export-cli sign-in)

## 1. OVERVIEW

Let the operator type the account email and secrets at the tool's own sign-in prompts.

The agent never types, asks for or stores a secret. The operator owns every secret entry at the terminal.

---

## 2. HOW IT WORKS

The source reads inputs in a fixed order. `Username` appears when no `-u` or `ET_USER_EMAIL` value exists. `Password` follows with echo off. With 2FA the tool asks `Enter the code from your authenticator app`. With two password mode it asks `Mailbox Password`. On a human verification challenge it prints a URL and waits for the operator to press ENTER.

The source allows three login attempts before it fails with `Failed to login: Max attempts reached`. Empty values, invalid choices and login errors allow three attempts. Prompt messages include `Failed to submit 2FA code`, `Failed to set mailbox password`, `Value can't be empty` and `Failed read value for '<label>'`.

### Failure handling

A failed TOTP code needs a fresh code from the authenticator app. A wrong mailbox password needs a retype at the prompt. A human verification prompt needs the browser challenge then ENTER in the terminal. The operator types every secret. Never use `-p`, `-m` or `-t` and never set `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD` or `ET_TOTP_CODE`.

### Credential storage and gaps

The source creates an in-process session. It shows no credential file, keychain item, token store or saved-login path. No persistent login is documented. Treat the sign-in as valid for that process only. The source has no sign-out or logout command. End the process to end the session. Ctrl+C asks the tool to exit as soon as possible.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Sign-in prompt order, retry count, credential storage and sign-out facts |
| `cli-proton-mail-export/references/command-reference.md` | Shared | Prompt table, accepted inputs and secret rules |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Sign-in and secret problem symptoms and fixes |
| `cli-proton-mail-export/SKILL.md` | Shared | Access risk class and operator sign-in rule |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and content rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/install-and-sign-in.md` | Manual playbook | INSTALL_AUTH scenario that checks the sign-in guidance and secret rule |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

---

## 4. SOURCE METADATA

- Group: Sign-In and Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `sign-in-and-access/terminal-sign-in-prompts.md`

Related references:
- [account-email-option.md](account-email-option.md) - `-u` and `ET_USER_EMAIL`
- [secret-options-never-used.md](secret-options-never-used.md) - forbidden secret flags and variables
- [install-and-verify.md](../tool-and-install/install-and-verify.md) - install and first run check
