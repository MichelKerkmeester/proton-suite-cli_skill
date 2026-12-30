---
title: "SSH keys and agent"
description: "Generate or import SSH keys into Proton Pass and serve, load, debug or daemonize them for SSH clients."
trigger_phrases:
  - "SSH keys and agent"
  - "proton pass ssh agent"
  - "ssh-agent"
  - "pass-cli ssh-agent"
version: 1.0.1.0
---

# SSH keys and agent (pass-cli ssh-agent / item create ssh-key)

## 1. OVERVIEW

Generate or import SSH keys into Proton Pass and serve, load, debug or daemonize them for SSH clients.

SSH keys live in a vault as key items. The agent either generates a new key or imports a private key from a file. The SSH agent commands then serve those keys to SSH clients, either in the foreground or as a background daemon.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli item create ssh-key generate --title <TITLE>` is Change. It accepts `--comment`, `--key-type` default `ed25519` with values `ed25519`, `rsa2048` and `rsa4096`, `--password` to enable a passphrase, `--share-id`, `--vault-name` and `--folder-id`. The docs say the passphrase can come from `PROTON_PASS_SSH_KEY_PASSWORD` or `PROTON_PASS_SSH_KEY_PASSWORD_FILE`. `pass-cli item create ssh-key import --from-private-key <PRIVATE_KEY_FILE> --title <TITLE>` is Change. It accepts `--password`, `--share-id`, `--vault-name` and `--folder-id` and imports an SSH private key from a file. `pass-cli ssh-agent start` is Access. It accepts `--socket-path`, `--share-id`, `--vault-name`, `--refresh-interval` default `30` seconds and `--create-new-identities <VAULT_NAME_OR_SHARE_ID>`, which also writes new SSH key items. `pass-cli ssh-agent load` is Access and accepts `--share-id` and `--vault-name`. It loads keys from Proton Pass into the system SSH agent. `pass-cli ssh-agent debug` is Read. It accepts `--share-id`, `--vault-name`, `--item-id`, `--item-title` and `-o, --output` of `human` or `json`. It reports valid and invalid key items with reasons and fingerprints and does not print private keys. `pass-cli ssh-agent daemon start` is Access. It accepts `--socket-path`, `--share-id`, `--vault-name`, `--refresh-interval` default `30` seconds, `--create-new-identities`, `--pid-file` default `~/.ssh/proton-pass-agent.pid` and `--log-file`. `pass-cli ssh-agent daemon status` is Read and shows daemon status and socket path per docs. It accepts `--pid-file`. `pass-cli ssh-agent daemon stop` is Change and stops the daemon and removes the PID file. It accepts `--pid-file`.

### Approval Points

Key generation and import are Change. Show the vault, title and key type and for import show the private key path, then wait for a yes. Starting the SSH agent, loading keys and starting the daemon are Access because they serve private keys. Show the vault, socket path and key scope, then wait for a yes. `ssh-agent daemon stop` is Change and needs a yes on the daemon. `ssh-agent debug` and `ssh-agent daemon status` are Read and run when the request asks for them.

### Edge Cases and Known Gaps

Binary help sets `--refresh-interval` default to 30 seconds for `ssh-agent start` and `ssh-agent daemon start`, while the docs text and sample output say one hour and 3600 seconds. Use the binary default of 30 or pass an explicit value. The docs say the Windows agent always listens on the well-known named pipe `\\.\pipe\openssh-ssh-agent` regardless of `--socket-path`, while binary help describes `--socket-path` as the named pipe identifier, so test on Windows before using a custom pipe path. The docs say the agent refreshes keys on its interval and re-adds them after `ssh-add -D`, so use `pass-cli ssh-agent load` when removals must stick. The docs say the agent does not refresh keys or create items from `ssh-add` while a session has a lock, so unlock the session first. If `ssh-agent debug` says a key is encrypted and no passphrase was found, import with `--password` and store the passphrase in a hidden field named `Password` or `Passphrase` per docs, or import an unlocked copy and delete it after.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | SSH key and SSH agent commands, flags and risk classes |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 7 SSH key steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Refresh interval, passphrase, lock and reappearance symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SSH_KEYS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/ssh-key-agent-start.md` | Manual playbook | Checks routing and the Access approval point for starting the SSH agent |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: SSH Keys
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `ssh-keys/ssh-keys-and-agent.md`

Related references:
- [item-creation.md](../vaults-and-items/item-creation.md) covers other item types
- [sign-in-and-session.md](../install-and-auth/sign-in-and-session.md) covers session lock behavior that affects the agent
