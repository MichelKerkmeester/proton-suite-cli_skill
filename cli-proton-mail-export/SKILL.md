---
name: cli-proton-mail-export
description: "Back up a Proton mailbox to EML and restore its own backups with proton-mail-export-cli, safely at the prompt."
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob]
version: 1.0.0.0
---

<!-- Keywords: proton mail export, proton-mail-export-cli, mailbox backup, export mailbox to eml, restore proton mail backup, proton mail export flags, proton mail export sign in -->

# Proton Mail Export

Run the official Proton Mail Export command line tool for mailbox backups and restores. It writes unencrypted EML files with JSON metadata and can restore only its own backups.

---

## 1. WHEN TO USE

### Activation Triggers

Use when:
- The operator asks to back up a Proton mailbox to local EML files.
- The operator asks to restore a backup made by `proton-mail-export-cli`.
- The operator asks to install, sign in to or troubleshoot Proton Mail Export.
- The request names `proton-mail-export-cli` or the Proton Mail Export Tool.

Keyword triggers: proton mail export, proton-mail-export-cli, backup proton mail, export mailbox to eml, restore proton mail backup, proton mail export flags, proton mail export login.

### When NOT to Use

- Reading or sending live mail through IMAP or SMTP. Use `cli-proton-mail-bridge`.
- Backing up files, photos or folders. Use `cli-proton-drive`.
- Restoring a backup that another tool made. Proton Mail Export restores only its own backups.
- Proton Calendar, Contacts, Wallet, Docs or other products without a CLI.

---

## 2. SMART ROUTING

Read [`ROUTER.md`](./ROUTER.md) before any other page of this packet. It maps the request to one intent and names the pages of that intent.

- One intent loads its own pages only. Two intents that fit equally well load both.
- When no keyword fits, choose the row in the router table that fits by meaning.
- When no row fits either, ask the questions of its fallback checklist instead of guessing.

---

## 3. HOW IT WORKS

1. Read the shared safety and privacy rules. They hold for every command here.
2. Confirm the install with `proton-mail-export-cli --help`. This is a Read command.
3. Pick the operation: `backup` or `restore`. Both are Change commands.
4. Sign in: the operator types the username and secret prompts in the terminal.
5. For backup, show the exact command, account and resolved folder. Wait for a yes.
6. For restore, show the exact command, backup folder and target account. Wait for a yes.
7. Run the command. Report its output and exit code without secrets.

### Sign-In

The tool asks `Username`, then `Password` with echo off. With two password mode it asks `Mailbox Password`. With 2FA it asks `Enter the code from your authenticator app`. On a human verification challenge it prints a URL and waits for the operator to press ENTER. The CLI allows three login attempts before it fails.

The agent never types, asks for or stores a secret. The operator types every secret at the prompt. Never use `-p`, `-m` or `-t` and never set `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD` or `ET_TOTP_CODE`.

### Risk Classes

| Command group | Risk class | What the agent does |
|---|---|---|
| `-h, --help` and version check | Read | Runs when the request asks for it |
| Sign-in prompts | Access | The operator signs in and types every secret |
| Backup (`-o backup` or `backup`) | Change | Shows command, account and path, then waits for a yes |
| Restore (`-o restore` or `restore`) | Change | Shows command, backup path and account, then waits for a yes |
| `-p`, `-m`, `-t` and secret environment variables | Access | Never uses them, because they expose a secret |

---

## 4. RULES

### ✅ ALWAYS

- Read [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md) before the first command.
- Let the operator sign in at the prompts. Hand over no secret value.
- Show the exact command, account and resolved path before backup or restore. Wait for a yes on that target.
- Store EML backups only on encrypted storage with restricted access. EML files and JSON metadata are not encrypted.
- Use lowercase `backup` or `restore` for `-o` and `ET_OPERATION`.
- Check the exit code, the finish line and the restore counts. The backup path and log path must be reported.

### ❌ NEVER

- Never use `-p`, `-m` or `-t`. Shell history and the process list keep the secret.
- Never set `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD` or `ET_TOTP_CODE`. Let the operator type secrets at the prompt.
- Never put a secret or mail content into a reply, log, tracked file or commit.
- Never run restore without a yes. It adds messages to the live mailbox.
- Never restore a backup from another tool. It takes only its own backups.
- Never promise pause or resume. The tool cannot pause and resume a backup.
- Never place an unencrypted backup in this repository, an unencrypted disk or a public cloud share.

### ⚠️ ESCALATE IF

- The restore account, backup folder or target path is unclear.
- The backup destination is not encrypted storage with restricted access.
- The operator wants to restore and duplicate messages could result.
- The installed tool or its help differs from this packet.
- Login fails three times or a human verification or 2FA prompt appears.
- The disk space warning says the destination is too small.

---

## 5. REFERENCES

- [`ROUTER.md`](./ROUTER.md): intent signals, resource map and machine router.
- [`references/command-reference.md`](./references/command-reference.md): every flag, environment variable, prompt, default folder and exit code.
- [`references/install-and-auth.md`](./references/install-and-auth.md): downloads, checksum check, sign-in, credential storage, sign-out and uninstall.
- [`references/export-workflows.md`](./references/export-workflows.md): real tasks from start to end with approval points and result checks.
- [`references/troubleshooting.md`](./references/troubleshooting.md): symptoms, causes, fixes and every online source difference.
- [`PRIVACY.md`](./PRIVACY.md): what Proton can see, what is stored where, what the tool reports and how to turn that off.
- [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md): shared risk classes, secrets and file rules.
- [`cli-landscape.md`](../shared/references/cli-landscape.md): every Proton product and whether it has a CLI.
- [Proton Mail Export support page](https://proton.me/support/proton-mail-export-tool): official product facts and downloads.
- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.

---

## 6. SUCCESS CRITERIA

- The command and flags match the source reference.
- The operator typed every secret at the prompt.
- Backup or restore waited for a yes on the exact target.
- Backup printed `Export Finished` and exited with `0`.
- Restore printed `Restore Finished`, the four import counts and exited with `0`.
- The backup is stored on encrypted storage and its path is reported.
- No secret value appears in the reply or any file.
- Anything not checked is stated plainly.

---

## 7. INTEGRATION POINTS

- **Hub mode**: `cli-proton-mail-export` in [`mode-registry.json`](../mode-registry.json).
- **Hub signals**: the `cli-proton-mail-export` entry in [`hub-router.json`](../hub-router.json).
- **Shared safety**: [`safety-and-privacy.md`](../shared/references/safety-and-privacy.md) applies before every command.
- **Tool surface**: the binary is `proton-mail-export-cli` and the mode allows only that binary.
- **Related packet**: [`cli-proton-mail-bridge`](../cli-proton-mail-bridge/SKILL.md) for live IMAP and SMTP mail access.

---

## 8. QUICK REFERENCE

| Goal | Command |
|---|---|
| Show help and flags | `proton-mail-export-cli --help` |
| Back up to a named folder | `proton-mail-export-cli -o backup -d "WorkBackup"` |
| Back up with the default folder prompt | `proton-mail-export-cli -o backup` |
| Restore a backup into the live mailbox | `proton-mail-export-cli -o restore -d "/path/to/WorkBackup"` |
| Restore with the backup path prompt | `proton-mail-export-cli -o restore` |
| Disable anonymous telemetry | `proton-mail-export-cli -k -o backup -d "WorkBackup"` |
