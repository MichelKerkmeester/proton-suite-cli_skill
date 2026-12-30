---
title: "Proton Mail Bridge for AI Agents"
description: "Use Proton Mail in the mail app you already like, or let a script send a message for you."
trigger_phrases:
  - "proton mail bridge cli"
  - "protonmail-bridge interactive shell"
  - "proton imap smtp bridge"
  - "proton mail bridge imap port"
  - "proton mail bridge setup"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Bridge

**Use Proton Mail in the mail app you already like, or let a script send a message for you.**

---

## 1. 📝 OVERVIEW

Bridge runs a small mail server on your own computer. Your mail app or script talks to that server, and Bridge talks to Proton. Your agent knows the official Bridge shell, so ports, certificates and accounts stop being a puzzle.

When something breaks, it starts with the message you see and works back to the fix.

**What's inside**

- **Mail App Setup** - the settings for Thunderbird, Outlook, Apple Mail and other IMAP apps
- **Mail from Scripts** - send through the local SMTP server, after your yes on the recipient and the text
- **Several Accounts** - add, sign out, repair or remove an account
- **One Mailbox or Many** - show all your addresses together or one mailbox per address
- **Ports and Security** - move Bridge to a free port and trust its certificate
- **Repair** - clear sync errors, check the mailbox state and read the logs

The [feature catalog](feature-catalog/feature-catalog.md) lists every feature with its commands.

---

## 2. 🚀 QUICK START

1. Install Bridge with the [install guide](references/install-and-auth.md).
2. Start the Bridge shell. This is the Linux command, and the guide has the one for macOS and Windows:

   ```bash
   protonmail-bridge --cli
   ```

3. Type `login` and sign in yourself.
4. Type `info` to see the settings for your mail app. It also shows the Bridge password, so keep that output to yourself.

---

## 3. 💬 WHAT YOU CAN ASK

Plain sentences are enough. Name Proton Mail Bridge, and say what you want:

```text
Help me set up Thunderbird with Proton Mail Bridge.
```

```text
My mail app says the Proton Bridge port is in use. Can you fix it?
```

```text
My mail client does not trust the Proton Bridge certificate. What do I do?
```

```text
Hide the All Mail folder in Proton Bridge.
```

---

## 4. 🔒 YOUR YES COMES FIRST

| Kind of command | Example | What your agent does |
|---|---|---|
| Read | List accounts or check the certificate | Runs it |
| Change | Change a port or a setting | Shows the command and waits |
| Access | Sign in, show the settings or send a message | Leaves passwords to you, and waits for a yes on the recipient and text |
| Destroy | Remove an account or reset Bridge | Shows what is lost on this computer and waits |

You sign in yourself. Your agent never asks for a password or a code. The [safety rules](../shared/references/safety-and-privacy.md) have the details.

---

## 5. ❓ FAQ

### Do I need a paid plan?

Yes. Bridge needs a paid Proton plan that includes Proton Mail.

### Which password goes in my mail app?

The Bridge password from `info`, not your Proton password. Read it yourself and do not paste it in a chat.

### Can it make a backup of my mailbox?

That is a job for [Proton Mail Export](../cli-proton-mail-export/README.md), which saves your mail as files.

### Is my mail still private with Bridge?

At Proton, yes. On your computer, your mail app keeps a copy that Proton does not protect. [Privacy](PRIVACY.md) explains where everything is.

---

## 6. 📚 RELATED DOCUMENTS

**Using Proton Mail Bridge**

- **[→ Install and Sign-In](references/install-and-auth.md)** - setup, step by step
- **[→ Workflows](references/bridge-workflows.md)** - seven tasks from start to finish
- **[→ Privacy](PRIVACY.md)** - what Proton can see and what stays on your computer
- **[→ Troubleshooting](references/troubleshooting.md)** - errors and what fixes them
- **[→ Command Reference](references/command-reference.md)** - every command and flag

**How this packet works**

- **[→ Skill](SKILL.md)** - the rules your agent follows
- **[→ Router](ROUTER.md)** - how a request finds the right page
- **[→ Test Playbook](manual-testing-playbook/manual-testing-playbook.md)** - prompts to try, no account needed
- **[→ Proton Suite](../README.md)** - all five tools
