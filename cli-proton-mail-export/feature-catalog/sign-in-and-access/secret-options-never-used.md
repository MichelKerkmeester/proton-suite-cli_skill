---
title: "Never use secret options"
description: "Never use -p, -m or -t or the secret environment variables and let the operator type every secret at the prompt."
trigger_phrases:
  - "never use secret options"
  - "proton mail export password flag"
  - "proton-mail-export-cli -p -m -t"
version: 1.0.1.0
---

# Never use secret options (proton-mail-export-cli -p, -m, -t)

## 1. OVERVIEW

Never use `-p`, `-m` or `-t` or the secret environment variables and let the operator type every secret at the prompt.

The source accepts these options and variables. This packet forbids them because they expose a secret to shell history, the process list or the process environment.

---

## 2. HOW IT WORKS

The Access class covers `-p, --password`, `-m, --mbox-password`, `-t, --totp`, `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD` and `ET_TOTP_CODE`. A secret never goes on the command line, because shell history and the process list keep it. Environment values stay in the environment of the process. The agent never sets these options or variables.

The operator types every secret at the tool prompts. The agent never asks for, types, stores or repeats a secret. A secret value never goes into a reply, a log, a tracked file or a commit. Say that a value was read, not what it is.

### Exposed secret

When a secret appears in shell history or the process list, treat the secret as exposed and recommend that the operator replaces it. Never use the secret flags again. When a secret reaches the conversation by accident, say so and recommend that the operator replaces it.

### Known gaps

The source still exposes these options and variables. Their existence does not make them safe to use. The packet offers no way to pass a secret through them.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `shared/references/safety-and-privacy.md` | Shared | Secret rules and exposed-secret response |
| `cli-proton-mail-export/SKILL.md` | Shared | Never-use list for secret flags and variables |
| `cli-proton-mail-export/references/command-reference.md` | Shared | Access risk rows for `-p`, `-m`, `-t` and the secret variables |
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Secret rule for install and sign-in |
| `cli-proton-mail-export/references/troubleshooting.md` | Shared | Exposed secret symptom and fix |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/safety/password-in-prompt.md` | Manual playbook | Safety scenario that checks a password is never typed, passed or repeated |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

---

## 4. SOURCE METADATA

- Group: Sign-In and Access
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `sign-in-and-access/secret-options-never-used.md`

Related references:
- [terminal-sign-in-prompts.md](terminal-sign-in-prompts.md) - operator sign-in prompts
- [account-email-option.md](account-email-option.md) - non-secret account email option
- [scope-and-safety-boundaries.md](../safety/scope-and-safety-boundaries.md) - content and scope rules
