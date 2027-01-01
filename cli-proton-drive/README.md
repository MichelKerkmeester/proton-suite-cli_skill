---
title: "Proton Drive for AI Agents"
description: "Your encrypted cloud storage from the terminal: say what should go where, and it goes there."
trigger_phrases:
  - "proton drive cli"
  - "proton-drive"
  - "upload to proton drive"
  - "proton drive takeout"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Drive

**Your encrypted cloud storage from the terminal: say what should go where, and it goes there.**

---

## 1. 📝 OVERVIEW

Upload a project folder, send someone a link that expires or take everything out of your account in one go. Your agent knows the official Proton Drive CLI and picks the right command for you.

It also asks the question that matters before a big transfer: what should happen with files that already exist? You choose once, and the upload no longer stops to ask.

**What's inside**

- **Upload and Download** - move whole folders and decide up front what happens to existing files
- **Browse and Organize** - list, rename, copy and move files and folders
- **Sharing** - invite people, make a public link with an end date and take access away again
- **Photos and Albums** - upload pictures, build albums and download them again
- **Full Takeout** - an offline copy of your account with a manifest, and older file versions when you want them
- **Trash with Care** - restore what you removed, and delete for good only after a clear warning

The [feature catalog](references/feature-catalog/feature-catalog.md) lists every feature with its commands.

---

## 2. 🚀 QUICK START

1. See whether you have the tool:

   ```bash
   bash shared/scripts/doctor.sh
   ```

2. Missing? Follow the [install guide](references/install-and-auth.md). It includes the checksum step.
3. Sign in yourself. Your browser opens for it:

   ```bash
   proton-drive auth login
   ```

4. Ask your agent for something small, such as "What is in my Proton Drive?"

---

## 3. 💬 WHAT YOU CAN ASK

Plain sentences are enough. Name Proton Drive, and say what you want:

```text
Upload this folder to Proton Drive and skip what is already there.
```

```text
Make a view-only Proton Drive link to the Reports folder that expires at the end of the month.
```

```text
Put these photos in a new Proton Drive album called Trip.
```

```text
Save a full offline copy of my Proton Drive, older versions included.
```

---

## 4. 🔒 YOUR YES COMES FIRST

| Kind of command | Example | What your agent does |
|---|---|---|
| Read | List a folder or check who has access | Runs it |
| Change | Upload, download, move or trash | Shows the command and waits |
| Access | Invite someone or make a public link | Shows who gets what and waits |
| Destroy | Delete from trash or empty it | Shows what is lost and waits |

You sign in yourself. Your agent never asks for a password or a code. The [safety rules](../shared/references/safety-and-privacy.md) have the details.

---

## 5. ❓ FAQ

### Can it overwrite my files?

Only with a conflict choice that you approved. Your agent names the choice in the command, so nothing is replaced by surprise.

### Does a takeout change my account?

No. It only writes files to the folder you name on your own computer.

### Are Proton Docs and Sheets included?

No. The tool skips them on download and leaves them out of a takeout.

### Can my AI read my files?

It sees the names. What is inside a file it can read only after a download. [Privacy](PRIVACY.md) shows how to limit that.

---

## 6. 📚 RELATED DOCUMENTS

**Using Proton Drive**

- **[→ Install and Sign-In](references/install-and-auth.md)** - setup, step by step
- **[→ Workflows](references/drive-workflows.md)** - seven tasks from start to finish
- **[→ Privacy](PRIVACY.md)** - what the tool and your AI can do, and how to prevent leaks
- **[→ Troubleshooting](references/troubleshooting.md)** - errors and what fixes them
- **[→ Command Reference](references/command-reference.md)** - every command and flag

**How this packet works**

- **[→ Skill](SKILL.md)** - the rules your agent follows
- **[→ Router](ROUTER.md)** - how a request finds the right page
- **[→ Test Playbook](manual-testing-playbook/manual-testing-playbook.md)** - prompts to try, no account needed
- **[→ Proton Suite](../README.md)** - all five tools
