---
title: Proton Pass Workflows
description: Eight Proton Pass CLI tasks from start to end with commands, approval points and result checks.
trigger_phrases:
  - "proton pass workflow"
  - "proton pass agent token workflow"
  - "inject proton pass secret"
  - "proton pass run script"
  - "share proton pass vault"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Pass Workflows

Follow these tasks from the first command to the check at the end. Each task names the exact approval point and how to verify the result without printing a secret.

---

## 1. OVERVIEW

### Purpose

Shows real Proton Pass CLI tasks with the commands to run, the point where the agent stops for approval and the check that proves the result. The tasks prefer agent tokens with the `viewer` role and use `run` or `inject` so secret values stay out of the conversation.

### When to Use

- The operator asks for a Proton Pass task and you need a known-good sequence.
- You need to know when to ask for approval inside a task.
- You need to know how to verify a change without reading a secret.
- You want an example that covers agents, sharing, SSH or export.

### Boundaries

- **In scope**: task steps for install and sign-in, secret use, agent tokens, item creation, sharing, SSH keys and export.
- **Out of scope**: exact flags and risk classes belong in [command-reference.md](./command-reference.md). Install details and environment variables belong in [install-and-auth.md](./install-and-auth.md). Documentation differences belong in [troubleshooting.md](./troubleshooting.md).

### Key Sources

- `commands/contents/run.md`, `commands/contents/inject.md` and `commands/contents/secret-references.md` in the Proton docs: secret use.
- `commands/agent.md` and `commands/personal-access-token.md` in the Proton docs: agent tokens, viewer role, `PROTON_PASS_AGENT_REASON` and `agent monitor`.
- `commands/item.md`, `commands/vault.md`, `commands/ssh-agent.md` and `commands/export.md` in the Proton docs: item, sharing, SSH and export steps.
- `pass-cli --help` 2.8.2: confirmed flags and defaults.

---

## 2. WORKFLOW 1: INSTALL AND SIGN IN

Goal: install `pass-cli` 2.8.2, check the hash and sign the operator in.

Commands:

```bash
curl -fsSL https://proton.me/download/pass-cli/install.sh | bash
pass-cli --version
pass-cli login
pass-cli info
```

On Windows use the PowerShell install from [install-and-auth.md](./install-and-auth.md). Compare the downloaded file hash with the table in section 3 of that file.

Approval point: installing the binary is a Change to the machine. Show the exact install command and wait for a yes. Sign-in is Access. The operator runs `pass-cli login`, opens the printed URL and types any extra password at the prompt.

Result check: `pass-cli --version` prints the installed version. `pass-cli info` shows the signed-in account and session details without an error. The agent never sees the password, extra password or token.

---

## 3. WORKFLOW 2: PASS A SECRET TO A SCRIPT WITH RUN

Goal: give a script a database password from Proton Pass without printing it.

Commands:

```bash
DB_PASSWORD='pass://Work/Database/password' pass-cli run -- ./deploy.sh
pass-cli run --env-file .env.production -- ./deploy.sh
```

The `.env.production` file holds a line such as `DB_PASSWORD=pass://Work/Database/password`. Keep that file out of git. The `run` command resolves `pass://` values and passes them to the child process. It masks secret values in child output by default.

Approval point: `run` hands secrets to the child process, so it is Access. Show the exact command, the script path and the reference paths. Wait for a yes. Do not add `--no-masking` unless the operator asks and accepts the exposure.

Result check: the script runs and reports success. Any echoed secret shows as `<concealed by Proton Pass>` in stdout and stderr. The agent reports the script result and never echoes the value.

---

## 4. WORKFLOW 3: FILL A TEMPLATE FILE WITH INJECT

Goal: write a config file with secret references filled in and keep the secret out of chat.

Template file `config.yaml.template`:

```yaml
database:
  username: {{ pass://Work/Database/username }}
  password: {{ pass://Work/Database/password }}
```

Commands:

```bash
pass-cli inject --in-file config.yaml.template --out-file config.yaml
pass-cli inject --in-file config.yaml.template --out-file config.yaml --force
```

Approval point: `inject` is Access because it writes secret values. Show the template path, the output path and the references. Wait for a yes on that output path. Use `--force` only after a separate yes to overwrite that exact file.

Result check: the output file exists and its mode is `0600` by default on Unix. Confirm the mode with your system file tool and do not print the file contents. Give the path to the program that needs it.

---

## 5. WORKFLOW 4: CREATE AN AGENT TOKEN AND REVIEW ITS AUDIT LOG

Goal: give an AI agent read-only access to one vault and review what it did.

Commands run by the operator as the user account:

```bash
pass-cli agent create my-agent --expiration 1m --vault "Work"
pass-cli agent access grant my-agent --vault-name "Work" --role viewer
pass-cli agent monitor my-agent
pass-cli agent list
```

The `agent create` output contains the token string. The docs say this is the only time the token is shown. The operator stores it and never pastes it into the conversation. If the agent was created without `--vault`, run the `agent access grant` command to add the vault with the `viewer` role.

Commands set up by the operator for the agent environment:

```bash
export PROTON_PASS_SESSION_DIR="/tmp/pass-agent-my-agent"
read -rs PROTON_PASS_PERSONAL_ACCESS_TOKEN && export PROTON_PASS_PERSONAL_ACCESS_TOKEN   # the operator pastes it, nothing is shown
pass-cli login
DB_PASSWORD='pass://Work/Database/password' pass-cli run -- ./deploy.sh
PROTON_PASS_AGENT_REASON="Check deploy login user" pass-cli item view --vault-name "Work" --item-title "Deploy login" --field username
```

The docs list `item view`, `item create`, `item update`, `item trash`, `item untrash`, `item move` and `vault update` as audited commands that require `PROTON_PASS_AGENT_REASON`. The reason must be non-empty and at most 300 characters. Prefer `run` or `inject` for the secret itself. The `item view` line shows the required reason syntax only. It reads a non-secret field. The docs do not state whether `run` and `inject` require a reason.

Approval point: `agent create` and `agent access grant` are Access. Show the agent name, expiry, vault and role. Wait for a yes. Confirm the role is `viewer`. Use `editor` or `manager` only when the task needs writes.

Result check: `pass-cli agent monitor my-agent` lists audit entries with the action, vault, item and reason. `pass-cli agent list` shows the agent and its expiry. The agent cannot change items in the vault with the `viewer` role.

---

## 6. WORKFLOW 5: CREATE A LOGIN WITHOUT PRINTING THE PASSWORD

Goal: add a login to a vault and let the tool generate the password.

Commands:

```bash
pass-cli vault list
pass-cli item create login --vault-name "Work" --title "Example service" --username "alex@example.com" --generate-password --url "https://example.com"
pass-cli item list --vault-name "Work" --filter-type login
PW='pass://Work/Example service/password' pass-cli run -- sh -c 'test -n "$PW" && echo present'
```

Approval point: `item create` is Change. Show the vault, item title, username, URL and password method. Wait for a yes. Do not pass `--password` on the command line.

Result check: `item list` shows the new login title and ID. The `run` check prints `present` when the secret reference resolves and prints no secret value.

---

## 7. WORKFLOW 6: SHARE A VAULT WITH A VIEWER

Goal: give another person read access to a vault and confirm the new member.

Commands run by the owner:

```bash
pass-cli vault list
pass-cli vault share --vault-name "Work" alex@example.com --role viewer
pass-cli vault member list --vault-name "Work" --output json
```

Commands run by the recipient:

```bash
pass-cli invite list
pass-cli invite accept <INVITE_ID>
pass-cli share list
```

Binary help takes a plain `<INVITE_ID>` positional argument for `invite accept`. The docs show the old `--invite-token` flag.

Approval point: `vault share` is Access. Show the vault, recipient and role. Wait for a yes. Use `viewer` unless the task needs edits. `invite accept` is also Access and the recipient approves it.

Result check: `vault member list` shows the recipient with the viewer role after acceptance. The recipient sees the vault in `share list` and can read items without changing them.

---

## 8. WORKFLOW 7: STORE AND USE AN SSH KEY

Goal: create or import an SSH key in a vault and use it with the SSH agent.

Commands:

```bash
pass-cli item create ssh-key generate --vault-name "Work" --title "Deploy key" --key-type ed25519
pass-cli item create ssh-key import --vault-name "Work" --title "Imported key" --from-private-key ~/.ssh/id_ed25519
pass-cli ssh-agent debug --vault-name "Work"
pass-cli ssh-agent start --vault-name "Work" --refresh-interval 30
```

The `--refresh-interval` default in binary help 2.8.2 is 30 seconds. The docs give an hourly default. Use the binary value.

Approval point: key generation and import are Change. Show the vault, title and key type. For import, show the private key path and wait for a yes. Starting the SSH agent is Access because it serves private keys to SSH clients. Show the vault and socket path, then wait for a yes.

Result check: `ssh-agent debug` reports the key as valid with its algorithm and fingerprint. In another shell, follow the printed `export SSH_AUTH_SOCK=...` line and run `ssh-add -L`. The key appears in the list. For background use, `pass-cli ssh-agent daemon start` replaces `start` and `pass-cli ssh-agent daemon status` reports the state.

---

## 9. WORKFLOW 8: EXPORT AN ENCRYPTED ARCHIVE

Goal: write an offline HTML archive of one vault with encryption and attachments.

Commands:

```bash
read -rs ARCHIVE_PASSWORD && export ARCHIVE_PASSWORD   # the operator types it, nothing is shown
pass-cli export archive --vault-name "Work" --include-attachments --encrypt --password-env ARCHIVE_PASSWORD --output ~/Documents/work-archive.html
```

The operator types `ARCHIVE_PASSWORD` in their own terminal and runs the export there. The agent never reads or repeats it. Without `--password-env`, the docs say the tool prompts for the password twice.

Approval point: `export archive` is Access because it writes decrypted vault data to a file. Show the vault, whether attachments are included, the encryption choice and the output path. Wait for a yes. Put the file in a folder the operator names, outside this repository.

Result check: the file exists at the output path. Opening it in a browser asks for the password before showing content. The archive still holds sensitive data if it is unencrypted, so confirm the file is stored safely and do not print its contents.

---

## 10. RELATED RESOURCES

- [`command-reference.md`](./command-reference.md): every command and flag with risk class.
- [`install-and-auth.md`](./install-and-auth.md): install, checksum, sign-in, storage and environment variables.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes, fixes and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
- [`SKILL.md`](../SKILL.md): packet rules and quick reference.
