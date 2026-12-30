---
title: "Proton Pass: Privacy and Data Protection"
description: "What Proton can see when you use Proton Pass, what stays on your computer, what the tool reports and how to stay safe."
trigger_phrases:
  - "proton pass privacy"
  - "proton pass data protection"
  - "proton pass telemetry"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Pass: Privacy and Data Protection

**Proton cannot read what is in your vaults. The weak spot is your own computer, at the moment a secret is shown or written to a file.**

---

## 1. OVERVIEW

- Every field is encrypted before it leaves your computer, also usernames, web addresses and notes.
- Alias addresses are the exception, because Proton needs them to forward your mail.
- The key to your local data sits in the password store of your system.
- Anonymous usage statistics are on until you turn them off.
- A secret that is printed, exported or filled into a file is no longer protected by Proton.

---

## 2. WHAT PROTON CAN SEE

| Data | Can Proton read it? |
|---|---|
| Passwords, usernames, web addresses, notes | No, end-to-end encrypted |
| Metadata of your items | Encrypted as well, according to Proton |
| Email aliases | Yes, Proton needs them for forwarding |
| Keys of a shared vault | No, encrypted for the person you share with |

---

## 3. WHAT IS ON YOUR COMPUTER

| What | Where | Encrypted? |
|---|---|---|
| Session and local data | Session folder of the tool | Encrypted |
| The key for that data | macOS Keychain, Windows Credential Manager or the Linux kernel keyring | Protected by your system |
| The same key with `PROTON_PASS_KEY_PROVIDER=fs` | `local.key` beside the data | No, plain text that only your user can read |
| An archive without `--encrypt` | The file you name | No, anyone can open it |
| A file filled by `inject --out-file` | The file you name | No, it holds the real secrets |

---

## 4. WHAT THE TOOL REPORTS TO PROTON

Proton says it sends anonymous statistics about actions, such as "item created of type note", and never any contents. The tool also checks for updates.

**Turn it off**

- Set `PROTON_PASS_DISABLE_TELEMETRY` to stop the statistics and clear what was saved.
- Or turn off "Collect usage diagnostics" in your [Proton account](https://account.proton.me/pass/security), for all your apps.
- Set `PROTON_PASS_NO_UPDATE_CHECK=1` to stop the update checks.

---

## 5. HOW TO STAY SAFE

- Use `run` or `inject` for scripts. `item view`, `item totp` and `item list --show-secrets` print secrets on the screen.
- Give an agent its own token with one vault, the viewer role and an end date.
- An agent has to give a reason for each audited action. Proton stores that reason encrypted in the log.
- Always add `--encrypt` to an archive, and keep it on an encrypted disk.
- What your agent reads also goes to the company behind that AI. Ask for the minimum, and see [Privacy across the Proton Suite](../PRIVACY.md).

---

## 6. CLEAN UP

`pass-cli logout` ends the session at Proton and removes the local key and session data. Delete archives and filled files yourself.

---

## 7. SOURCES

Checked on 30 December 2026. Proton's policies say what Proton promises. The source code shows what the tool does.

- [Proton Pass privacy policy](https://proton.me/pass/privacy-policy)
- [Proton Pass security model](https://proton.me/blog/proton-pass-security-model)
- [Pass CLI documentation](https://github.com/protonpass/pass-cli)
