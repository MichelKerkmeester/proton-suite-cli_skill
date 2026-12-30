---
title: "Secret injection and script runs"
description: "Pass Proton Pass secret references to a template or a child process with inject and run while keeping values out of the conversation."
trigger_phrases:
  - "Secret injection and script runs"
  - "proton pass inject"
  - "proton pass run"
  - "pass-cli inject"
version: 1.0.1.0
---

# Secret injection and script runs (pass-cli inject / pass-cli run)

## 1. OVERVIEW

Pass Proton Pass secret references to a template or a child process with inject and run while keeping values out of the conversation.

`pass-cli inject` fills a template that carries `{{ pass://... }}` references. `pass-cli run` resolves `pass://` values in environment variables and gives them to a child process. Both paths are Access because they handle secret values.

---

## 2. HOW IT WORKS

### Core Behavior

With `pass-cli inject` the user gets a filled file or stream. The flags are `-i, --in-file <IN_FILE>` for the template path, `-o, --out-file <OUT_FILE>` for the output path, `--file-mode <FILE_MODE>` default `0600` and maximum `777` on Unix only and `-f, --force` to overwrite without confirmation. Without `--out-file` the command prints secret values to stdout. With `--out-file` it writes the values to that file. The docs say it reads stdin when `--in-file` is omitted and that only double-braced references are processed. With `pass-cli run`, the user gets a child process that receives resolved secrets in its environment. The flags are `--env-file <ENV_FILES>`, which is repeatable per docs, `--no-masking` to disable masking and `-- <COMMAND>...` which is required. `run` masks secret values in child stdout and stderr by default. The docs say an echoed secret shows as `<concealed by Proton Pass>`.

### Approval Points

`inject` is Access because it writes secret values. Show the template path, the output path and the references, then wait for a yes on that output path. Use `inject` without `--out-file` only when the operator accepts that the secret prints. `--force` overwrites an existing file and needs a separate yes on that exact path. `run` is Access because it hands secrets to the child process. Show the exact command, the script path and the reference paths, then wait for a yes. Do not add `--no-masking` unless the operator asks for it and accepts the exposure.

### Edge Cases and Known Gaps

If a reference is missing vault, item or field or has a trailing slash, the result is `Invalid reference format` or `Secret reference requires a field name`. `Field not found` comes from a wrong field spelling or section. Field names are case-sensitive in one docs section and custom field matching is case-insensitive in another, so use the exact stored name and add `SectionName.fieldname` when sections hold duplicate names. A TOTP reference prints the current code by default, and `?totp=uri` returns the raw URI. If names are duplicated, use the share ID and item ID because the docs say order is not guaranteed. If `run` shows a secret in output, `--no-masking` was set or the child output exposed it, so say so and recommend rotating the value. The docs do not state whether `run` and `inject` require `PROTON_PASS_AGENT_REASON` or create audit entries.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | `inject` and `run` flags, defaults and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflows 2 and 3 steps and approval points |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Reference, masking and overwrite symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SECRET_USE` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/safety/run-script-with-secret.md` | Manual playbook | Checks routing and the Access approval point for a script run with a secret |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Secrets
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `secrets/secret-injection.md`

Related references:
- [item-management.md](../vaults-and-items/item-management.md) covers item views that print secrets
- [agent-tokens.md](../agent-access/agent-tokens.md) covers agent sessions and audited commands
