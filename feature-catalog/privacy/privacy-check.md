---
title: "Privacy Check"
description: "Blocks personal data and secrets before a commit or a push."
trigger_phrases:
  - "privacy check"
  - "privacy check"
  - "block personal data"
  - "install hooks"
version: 1.0.1.0
---

# Privacy Check

## 1. OVERVIEW

Blocks personal data and secrets before a commit or a push.

---

## 2. HOW IT WORKS

The check looks for email addresses, home folder paths, Proton Pass tokens, one-time password secrets, private keys, GitHub tokens and Proton share links. A private word list on your own machine adds your own terms.

`scripts/install-hooks.sh` turns it on for commits, commit messages and pushes. A finding names the rule, the file and the line and never prints the value.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `scripts/privacy-check.py` | Script | The rules and the modes |
| `scripts/install-hooks.sh` | Script | Turns the hooks on |
| `.githooks/run` | Hook | Runs the check and then your global hook |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `scripts/privacy-check.py` | Automated test | `--self-test` proves each rule |

---

## 4. SOURCE METADATA

- Group: Privacy
- Canonical catalog source: [`feature-catalog.md`](../feature-catalog.md)
- Feature file path: `feature-catalog/privacy/privacy-check.md`
