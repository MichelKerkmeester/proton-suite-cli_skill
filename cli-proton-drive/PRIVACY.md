---
title: "Proton Drive: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton Drive data, what the tool and the AI can do with it and how to prevent misuse and leaks."
trigger_phrases:
  - "proton drive ai privacy"
  - "what can the ai see in proton drive"
  - "proton drive data protection"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Drive: What Your AI Can See and Do

**Your AI can see the names of your files and who has access. It reads what is inside a file only after a download.**

---

## 1. OVERVIEW

- A normal list shows file and folder names, which can say a lot on their own.
- Your AI cannot read a file that is still in Proton Drive. After a download it can.
- The tool has no limited sign-in, so your AI works with your full Drive.
- Your AI asks before it uploads, shares or deletes.

What your AI sees goes to the company behind it. Depending on your plan and settings, that company can keep it or use it for training. Many AI tools also save the chat on your computer.

---

## 2. WHAT THE TOOL CAN DO

- **Look up**: files, folders, sizes, photos, albums and who has access.
- **Move files**: upload and download, also whole folders.
- **Change**: rename, copy, move, trash and restore.
- **Share**: invite people and make or remove a public link.
- **Copy out**: save your whole Drive to your computer with a takeout.
- **Destroy**: delete for good, empty the trash or delete an album.

**At worst:** This tool has no limited sign-in. Someone who misuses your AI could download everything, share it with a public link or delete it for good.

---

## 3. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| File names, folder names, sizes and dates | Yes, in a normal list |
| Who has access, their email address and the public link | Yes, when you ask about sharing |
| Names of albums and photos | Yes, when you ask for them |
| What is inside a file | Not in Drive. After a download, your AI can open it |
| A full takeout | Yes, every file in that folder can be opened |
| Your Proton password | No, you sign in through the browser |

---

## 4. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| List folders and check sharing | Does it when you ask |
| Upload, download, rename, move or trash | Asks first |
| Invite someone or make a public link | Asks first and says who gets what |
| Delete for good or empty the trash | Asks first and says what is lost |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

---

## 5. HOW TO PREVENT MISUSE AND LEAKS

### Before You Start

- Keep files that no AI should ever touch out of this account, or do not sign this tool in.
- Make sure you have a second copy of files you cannot lose.
- Pick a download folder outside the folder where your AI works.

### While Your AI Works

- Name the folder you mean, so your AI does not list your whole Drive.
- Check the email address and the role before you say yes to an invite.
- Give a public link an end date. Anyone who has the link can open it.
- Set a link password in the Proton Drive app, and not in the chat.
- Say no when an upload would replace files and you did not ask for that.

### When You Are Done

- Ask for the sharing status of what you shared, and remove links you no longer need.
- Delete downloads and takeouts you no longer need.
- Run `proton-drive auth logout`. Until then, your AI can use your Drive.

### Block Commands in Your AI Tool

This example is for Claude Code. Add it to `.claude/settings.json`. `deny` blocks a command and `ask` always asks you first. Other AI tools have settings like this too.

```json
{
  "permissions": {
    "deny": [
      "Bash(proton-drive filesystem delete *)",
      "Bash(proton-drive filesystem empty-trash *)",
      "Bash(proton-drive album delete *)",
      "Bash(proton-drive sharing set-url *)"
    ],
    "ask": [
      "Bash(proton-drive *)"
    ]
  }
}
```

These rules stop the usual form of a command. A script can still go around them, so keep the other steps too.

### When Something Went Wrong

1. Remove the public link or the person with `sharing remove-url` or `sharing remove`. A copy that someone already made stays with them.
2. Restore files from the trash. After a delete for good, only your second copy helps.

---

## 6. WHAT PROTON SEES

Proton cannot read your files or their names. It does see times, sizes and who has access. Turn off usage diagnostics in your Proton account to stop the statistics of this tool.

---

## 7. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Drive CLI source](https://github.com/ProtonDriveApps/sdk/tree/main/cli)
- [Proton Drive privacy policy](https://proton.me/drive/privacy-policy)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
