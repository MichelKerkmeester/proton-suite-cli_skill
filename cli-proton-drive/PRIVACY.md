---
title: "Proton Drive: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton Drive data, what it can do with it and how to limit that."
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

## 2. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| File names, folder names, sizes and dates | Yes, in a normal list |
| Who has access, their email address and the public link | Yes, when you ask about sharing |
| Names of albums and photos | Yes, when you ask for them |
| What is inside a file | Not in Drive. After a download, your AI can open it |
| A full takeout | Yes, every file in that folder can be opened |
| Your Proton password | No, you sign in through the browser |

---

## 3. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| List folders and check sharing | Does it when you ask |
| Upload, download, rename, move or trash | Asks first |
| Invite someone or make a public link | Asks first and says who gets what |
| Delete for good or empty the trash | Asks first and says what is lost |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

---

## 4. HOW TO LIMIT IT

- Name the folder you mean, so your AI does not list your whole Drive.
- Download to a folder that your AI cannot open when it does not need the contents.
- Do not ask for a list of a folder with private file names. Use the app for that one.
- Do not type a link password in the chat. Set it in the Proton Drive app.
- Run `proton-drive auth logout` when you are done. Until then, your AI can use your Drive.

---

## 5. WHAT PROTON SEES

Proton cannot read your files or their names. It does see times, sizes and who has access. Turn off usage diagnostics in your Proton account to stop the statistics of this tool.

---

## 6. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Drive CLI source](https://github.com/ProtonDriveApps/sdk/tree/main/cli)
- [Proton Drive privacy policy](https://proton.me/drive/privacy-policy)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
