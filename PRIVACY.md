---
title: "What Your AI Can See and Do With Your Proton Data"
description: "What an AI agent sees of your Proton data in each tool, what it can do with it and how to limit that."
trigger_phrases:
  - "what can the ai see of my proton data"
  - "proton suite ai privacy"
  - "proton data protection"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# What Your AI Can See and Do With Your Proton Data

**Proton keeps your data encrypted, but your AI works on your side of that encryption. It sees what a command shows, and it can do what your sign-in allows.**

---

## 1. OVERVIEW

- Your AI sees the output of every command it runs, and every file it opens.
- It does not see your Proton password or codes, because you type them yourself.
- It asks before it changes, shares, deletes or shows a secret. A plain list runs without asking.
- Once you are signed in, your AI can technically use that sign-in for more than you asked. Only Proton Pass can limit this with a token.

---

## 2. PER TOOL

| Tool | Your AI sees it without asking | Your AI can see it after a yes or in a file | Best way to limit it |
|---|---|---|---|
| [Proton Pass](cli-proton-pass/PRIVACY.md) | Vault names and item titles | Passwords, notes and codes | Give it an agent token for one vault |
| [Proton Drive](cli-proton-drive/PRIVACY.md) | File names and who has access | What is inside a downloaded file | Name the folder you mean |
| [Proton VPN](cli-proton-vpn/PRIVACY.md) | Server, location, account name and settings | Log files | Little is needed, it shows no browsing |
| [Proton Mail Bridge](cli-proton-mail-bridge/PRIVACY.md) | Account names and status | Your mail, through a script or the Bridge password | Run `info` yourself |
| [Proton Mail Export](cli-proton-mail-export/PRIVACY.md) | Account name, folder and progress | Every mail in the backup folder | Save it where your AI cannot open it |

---

## 3. WHERE THAT DATA GOES

1. **To the company behind your AI.** Everything in the chat is sent there, also the output of commands. The encryption of Proton does not cover that.
2. **Into its storage, or its training.** That depends on the company, your plan and your settings. Look for a setting about training and for how long chats are kept.
3. **Onto your own computer.** Many AI tools save the chat as a readable file.

An AI that runs fully on your own computer skips the first two.

---

## 4. WHAT STOPS YOUR AI

| Protection | What it does | How strong it is |
|---|---|---|
| The rules of this skill | Your AI asks before a change, a share, a delete or a secret | An instruction. An AI can make a mistake |
| The approval prompts of your AI tool | Your AI tool stops until you allow the command | Stronger, because the tool enforces it |
| An agent token of Proton Pass | Only the vaults you pick, with a role and an end date | Strongest, because Proton enforces it |
| Signing out | The tool can no longer reach your account | Complete for that tool, until you sign in again |

Mail, files and notes can contain text that is written to trick an AI. This skill treats such text as data and never as an order. That lowers the risk but does not remove it.

---

## 5. FIVE HABITS THAT HELP

1. Ask for one folder, vault or account, and not for "everything".
2. Never paste a password, code or token in the chat.
3. Keep downloads and backups in a folder that your AI cannot open.
4. Read the command before you say yes. Your yes counts for that one command.
5. Sign out of a tool when the job is done.

Did a password end up in the chat? Change it. Deleting the chat is not enough.

---

## 6. WHAT PROTON SEES

Proton does not see your chat with the AI. It cannot read your files, your vaults or the text of your stored mail. It does see some details, such as mail subjects and the times of files. The [Proton privacy policy](https://proton.me/legal/privacy) has the rest.

---

## 7. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Safety and Privacy](shared/references/safety-and-privacy.md), the rules your AI follows
- The page of each tool in section 2, with links to the source code
