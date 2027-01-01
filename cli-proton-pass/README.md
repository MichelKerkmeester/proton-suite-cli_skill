---
title: "Proton Pass for AI Agents"
description: "Put your password manager to work in the terminal, without putting your passwords in a chat."
trigger_phrases:
  - "proton pass cli packet"
  - "pass-cli helper"
  - "proton pass agent token"
  - "pass-cli quick start"
  - "proton pass command reference"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Pass

**Put your password manager to work in the terminal, without putting your passwords in a chat.**

---

## 1. 📝 OVERVIEW

Ask for a login, a deploy script that needs a database password or a safe way to let an AI agent in. Your agent knows the official Proton Pass CLI and uses it so that secret values stay out of the conversation.

Most tools make you copy a password to use it. Here a script gets a reference such as `pass://Work/Database/password`, and Proton Pass fills in the value only while the script runs.

**What's inside**

- **Secrets in Scripts** - run a program or fill a config file with real values that never appear in the reply
- **Agent Access** - give an AI agent its own token that reaches only the vaults you pick, expires and keeps a log
- **Vaults and Items** - find, create, update, move and restore logins, notes, cards and more
- **Sharing** - invite people to a vault or a single item as viewer, editor or manager
- **SSH Keys** - keep keys in Proton Pass and serve them to Git and SSH
- **Password Tools** - generate strong passwords and passphrases, and read one-time codes
- **Encrypted Archive** - take an offline copy of your vaults, attachments included

The [feature catalog](references/feature-catalog/feature-catalog.md) lists every feature with its commands.

---

## 2. 🚀 QUICK START

1. See whether you have the tool:

   ```bash
   bash shared/scripts/doctor.sh
   ```

2. Missing? Follow the [install guide](references/install-and-auth.md). It includes the checksum step.
3. Sign in yourself:

   ```bash
   pass-cli login
   ```

4. Ask your agent for something small, such as "Which vaults do I have in Proton Pass?"

---

## 3. 💬 WHAT YOU CAN ASK

Plain sentences are enough. Name Proton Pass, and say what you want:

```text
Run ./deploy.sh with the database password from my Proton Pass Work vault, and do not show it.
```

```text
Give my coding agent read-only access to one Proton Pass vault for a month.
```

```text
My accountant needs to read one login in Proton Pass, but must not change it.
```

```text
Load the SSH key from Proton Pass so I can push to Git.
```

---

## 4. 🔒 YOUR YES COMES FIRST

| Kind of command | Example | What your agent does |
|---|---|---|
| Read | List vaults and items without secret values | Runs it |
| Change | Create, move or trash an item | Shows the command and waits |
| Access | Use a secret, share a vault or make a token | Shows who or what gets it and waits |
| Destroy | Delete an item or vault for good | Says that it cannot be undone and waits |

You sign in yourself. Your agent never asks for a password or a code. The [safety rules](../shared/references/safety-and-privacy.md) have the details.

---

## 5. ❓ FAQ

### Can my agent see my passwords?

Only when you approve a command that prints one. For scripts and config files it uses `run` and `inject`, which keep the value out of the conversation.

### What did the agent do with its token?

Ask for the log. It lists the audited actions with the vault, the item and the reason the agent gave.

### Do I need a paid plan?

Yes. Proton offers this CLI with Pass Plus, Pass Family, Pass Professional and its bundles, not with a free plan.

### Can my AI see everything in my vaults?

It sees the titles in a normal list, but no passwords. With an agent token it reaches only the vaults you pick. [Privacy](PRIVACY.md) shows how to set that up.

---

## 6. 📚 RELATED DOCUMENTS

**Using Proton Pass**

- **[→ Install and Sign-In](references/install-and-auth.md)** - setup, step by step
- **[→ Workflows](references/pass-workflows.md)** - eight tasks from start to finish
- **[→ Privacy](PRIVACY.md)** - what the tool and your AI can do, and how to prevent leaks
- **[→ Troubleshooting](references/troubleshooting.md)** - errors and what fixes them
- **[→ Command Reference](references/command-reference.md)** - every command and flag

**How this packet works**

- **[→ Skill](SKILL.md)** - the rules your agent follows
- **[→ Router](ROUTER.md)** - how a request finds the right page
- **[→ Test Playbook](manual-testing-playbook/manual-testing-playbook.md)** - prompts to try, no account needed
- **[→ Proton Suite](../README.md)** - all five tools
