---
title: "Proton Mail Export for AI Agents"
description: "Your whole mailbox in a folder of your own, and a way to put it back."
trigger_phrases:
  - "proton mail export"
  - "proton-mail-export-cli"
  - "backup proton mail"
  - "restore proton mail backup"
  - "export mailbox to eml"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Export

**Your whole mailbox in a folder of your own, and a way to put it back.**

---

## 1. 📝 OVERVIEW

Cleaning up, closing an account or just wanting a copy that is yours? Your agent runs the official Proton Mail Export CLI, names the folder before it starts and checks in the output that the backup really finished.

Every message becomes an EML file, a format that most mail apps can open. The details Proton keeps about it are saved beside it.

**What's inside**

- **Mailbox Backup** - every message as an EML file with its details in JSON
- **Restore** - put a backup made by this tool back into a Proton mailbox
- **Your Folder** - you choose the place, and the reply shows the full path first
- **Honest Results** - the exit code and the output are checked before it says "done"
- **Safe Sign-In** - you type your password in the tool, never on the command line
- **Quiet Runs** - anonymous telemetry can be turned off

The [feature catalog](references/feature-catalog/feature-catalog.md) lists every feature with its commands.

---

## 2. 🚀 QUICK START

1. Download and check the tool with the [install guide](references/install-and-auth.md).
2. Pick a folder on an encrypted disk, because the backup itself is not encrypted.
3. Ask your agent for the backup:

   ```text
   Back up my Proton mailbox to the folder WorkBackup on my encrypted disk.
   ```

4. Say yes to the command, then sign in yourself when the tool asks.

---

## 3. 💬 WHAT YOU CAN ASK

Plain sentences are enough. Name Proton Mail Export, and say what you want:

```text
Back up my Proton mailbox before I clean it up.
```

```text
Put my Proton Mail backup back into my mailbox.
```

```text
Proton Mail Export stopped with an error. Is my backup complete?
```

```text
Which option of Proton Mail Export turns off telemetry?
```

---

## 4. 🔒 YOUR YES COMES FIRST

| Kind of command | Example | What your agent does |
|---|---|---|
| Read | Show the help or check a finished run | Runs it |
| Change | Make a backup or restore one | Shows the command, the account and the full folder and waits |
| Access | Sign in | Leaves every password and code to you |

You sign in yourself. Your agent never asks for a password or a code. The [safety rules](../shared/references/safety-and-privacy.md) have the details.

---

## 5. ❓ FAQ

### Is the backup encrypted?

No. The files are readable by anyone who can open the folder, so keep them on an encrypted disk.

### Can I pause a large backup?

No. A run that you stop starts again from the beginning.

### Can it restore mail from another program?

No. It restores only its own backups. A restore adds messages to your mailbox, so it can create duplicates.

### Does it delete anything?

No. The tool has no command that deletes mail.

### Can my AI read the backup?

Yes, when it can open that folder. Save the backup somewhere else if you do not want that. [Privacy](PRIVACY.md) explains how.

---

## 6. 📚 RELATED DOCUMENTS

**Using Proton Mail Export**

- **[→ Install and Sign-In](references/install-and-auth.md)** - setup, step by step
- **[→ Workflows](references/export-workflows.md)** - seven tasks from start to finish
- **[→ Privacy](PRIVACY.md)** - what the tool and your AI can do, and how to prevent leaks
- **[→ Troubleshooting](references/troubleshooting.md)** - errors and what fixes them
- **[→ Command Reference](references/command-reference.md)** - every command and flag

**How this packet works**

- **[→ Skill](SKILL.md)** - the rules your agent follows
- **[→ Router](ROUTER.md)** - how a request finds the right page
- **[→ Test Playbook](manual-testing-playbook/manual-testing-playbook.md)** - prompts to try, no account needed
- **[→ Proton Suite](../README.md)** - all five tools
