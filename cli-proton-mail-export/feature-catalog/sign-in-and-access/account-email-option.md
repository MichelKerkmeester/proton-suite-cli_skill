---
title: "Set the account email"
description: "Set the Proton account email with -u or ET_USER_EMAIL so the Username prompt is skipped."
trigger_phrases:
  - "set the account email"
  - "proton mail export user option"
  - "proton-mail-export-cli -u"
version: 1.0.0.0
---

# Set the account email (proton-mail-export-cli -u)

## 1. OVERVIEW

Set the Proton account email with `-u` or `ET_USER_EMAIL` so the `Username` prompt is skipped.

The account email is not a secret. Keep passwords, mailbox passwords and 2FA codes out of this option and every other option.

---

## 2. HOW IT WORKS

Pass `-u alex@example.com` or set `ET_USER_EMAIL=alex@example.com`. The option is Read class and the help also names `ET_USER_EMAIL`. Use only the account email in this field. The example input is `alex@example.com`.

A command line option wins over an environment variable when the option value is not empty. A non-empty environment variable wins over a prompt. The `Username` prompt appears only when no `-u` or `ET_USER_EMAIL` value exists. A backup or restore that follows is still a Change command and waits for a yes on its exact command and target.

### Known gaps

The source help row for `-u, --user` misses a closing parenthesis. The option still parses and works. The source gives no default value for the option.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/command-reference.md` | Shared | `-u`, `ET_USER_EMAIL`, precedence and prompt condition |
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Environment variable table and sign-in prompt sequence |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Help text typo and sign-in symptoms |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and example values |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/command-lookup-flags.md` | Manual playbook | COMMAND_LOOKUP scenario that lists the flag surface |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

---

## 4. SOURCE METADATA

- Group: Sign-In and Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `sign-in-and-access/account-email-option.md`

Related references:
- [terminal-sign-in-prompts.md](terminal-sign-in-prompts.md) - password, 2FA and mailbox password prompts
- [secret-options-never-used.md](secret-options-never-used.md) - forbidden secret flags and variables
- [operation-selection.md](../options/operation-selection.md) - operation values and prompt
