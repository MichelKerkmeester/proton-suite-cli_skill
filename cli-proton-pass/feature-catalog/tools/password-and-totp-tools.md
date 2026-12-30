---
title: "Password and TOTP tools"
description: "Generate random passwords and passphrases, score a password and generate TOTP codes."
trigger_phrases:
  - "Password and TOTP tools"
  - "proton pass totp"
  - "pass-cli password generate"
  - "password score"
version: 1.0.0.0
---

# Password and TOTP tools (pass-cli password / pass-cli totp)

## 1. OVERVIEW

Generate random passwords and passphrases, score a password and generate TOTP codes.

These tools create new secrets from the command line or measure and compute from a secret the operator supplies. Every command in this group is Access because it prints a new secret or takes one on the command line.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli password generate random` is Access and prints a generated password. It accepts `--length` default `16`, `--numbers` default `true`, `--uppercase` default `true`, `--symbols` default `true`, all with values `true` or `false` and `--output` default `human` with values `human` and `json`. `pass-cli password generate passphrase` is Access and prints a generated passphrase. It accepts `--separator` default `hyphens` with values `hyphens`, `spaces`, `periods`, `commas`, `underscores`, `numbers` and `numbers-and-symbols`, `--capitalise` default `true` with `--capitalize` as an alias, `--numbers` default `true`, `--count` default `5` and `--output` default `human`. `pass-cli password score <PASSWORD>` is Access and takes a password as a positional argument. The docs say it prints the score and penalties. It accepts `--output` default `human`. `pass-cli totp generate <SECRET_OR_URI>` is Access. It takes a base32 secret or an `otpauth://` URI and prints a TOTP code. It accepts `--output` default `human` with values `human` and `json`.

### Approval Points

Show what secret is generated or exposed and where the value would go, then wait for a yes. Never place a real password or TOTP secret on the command line when it can stay in chat input or in a file the operator controls, because the command line stays in shell history and the process list. Report the score or fingerprint result without repeating the input secret.

### Edge Cases and Known Gaps

The docs say the default length of `password generate random` varies, while binary help gives `--length` default `16`. Pass `--length` explicitly when the size matters. The docs page omits `--output` on both generate commands and says JSON is rejected, while binary help has `--output` default `human` on both. The docs call `--separator` a character separator, while binary help lists the named values above. `pass-cli totp generate` has no docs page, so binary help is the flag source and it takes a secret or URI on the command line. Item TOTP codes use `pass-cli item totp` instead.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Password and TOTP commands, flags, defaults and risk classes |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Default length, separator and output flag symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `COMMAND_LOOKUP` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class and secret handling rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/password-generator-flags.md` | Manual playbook | Checks command lookup routing and the Access point for a generated password |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Tools
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `tools/password-and-totp-tools.md`

Related references:
- [item-management.md](../vaults-and-items/item-management.md) covers item TOTP codes and item fields
- [item-creation.md](../vaults-and-items/item-creation.md) covers creating an item with a generated password
