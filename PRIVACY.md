---
title: "What Your AI Can See and Do With Your Proton Data"
description: "What an AI agent sees of your Proton data in each tool, what the tools and the AI can do with it and how to prevent misuse and leaks."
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

## 2. WHAT THE TOOLS CAN DO

| Tool | It can | At worst |
|---|---|---|
| [Proton Pass](cli-proton-pass/PRIVACY.md) | Show, use, change, share, export and delete items | Every password is copied, or a vault is deleted |
| [Proton Drive](cli-proton-drive/PRIVACY.md) | Upload, download, share and delete files | Everything is downloaded, shared or deleted |
| [Proton VPN](cli-proton-vpn/PRIVACY.md) | Connect, disconnect and change settings | Your protection is turned off |
| [Proton Mail Bridge](cli-proton-mail-bridge/PRIVACY.md) | Give a mail app or script access to your mail | Your mail is read, or sent in your name |
| [Proton Mail Export](cli-proton-mail-export/PRIVACY.md) | Save your whole mailbox and put it back | Years of mail are readable on your disk |

Your AI can use all of this once you are signed in. The next sections show what it sees and what holds it back.

---

## 3. WHAT YOUR AI SEES PER TOOL

| Tool | Your AI sees it without asking | Your AI can see it after a yes or in a file | Best way to limit it |
|---|---|---|---|
| [Proton Pass](cli-proton-pass/PRIVACY.md) | Vault names and item titles | Passwords, notes and codes | Give it an agent token for one vault |
| [Proton Drive](cli-proton-drive/PRIVACY.md) | File names and who has access | What is inside a downloaded file | Name the folder you mean |
| [Proton VPN](cli-proton-vpn/PRIVACY.md) | Server, location, account name and settings | Log files | Little is needed, it shows no browsing |
| [Proton Mail Bridge](cli-proton-mail-bridge/PRIVACY.md) | Account names and status | Your mail, through a script or the Bridge password | Run `info` yourself |
| [Proton Mail Export](cli-proton-mail-export/PRIVACY.md) | Account name, folder and progress | Every mail in the backup folder | Save it where your AI cannot open it |

---

## 4. WHERE THAT DATA GOES

1. **To the company behind your AI.** Everything in the chat is sent there, also the output of commands. The encryption of Proton does not cover that.
2. **Into its storage, or its training.** That depends on the company, your plan and your settings. Look for a setting about training and for how long chats are kept.
3. **Onto your own computer.** Many AI tools save the chat as a readable file.

An AI that runs fully on your own computer skips the first two.

---

## 5. WHAT STOPS YOUR AI

| Protection | What it does | How strong it is |
|---|---|---|
| The rules of this skill | Your AI asks before a change, a share, a delete or a secret | An instruction. An AI can make a mistake |
| The approval prompts of your AI tool | Your AI tool stops until you allow the command | Stronger, because the tool enforces it |
| Blocked commands in your AI tool | The commands you list do not run | Stronger, but a script can go around it |
| The session lock of Proton Pass | The tool locks itself until you type your code | Strong while it is locked. Proton enforces it |
| An agent token of Proton Pass | Only the vaults you pick, with a role and an end date | Strongest, because Proton enforces it |
| Signing out | The tool can no longer reach your account | Complete for that tool, until you sign in again |

Mail, files and notes can contain text that is written to trick an AI. This skill treats such text as data and never as an order. That lowers the risk but does not remove it.

---

## 6. HOW TO PREVENT MISUSE AND LEAKS

### Before You Start

1. Install and sign in only to the tools you need.
2. Use an agent token for Proton Pass, with one vault and an end date.
3. Keep the approval prompts of your AI tool on. Never use a mode that skips them with these tools.
4. Block the commands you never want. The page of each tool has an example to copy.
5. Turn off training on your chats in your AI account.

### While Your AI Works

1. Ask for one folder, vault or account, and not for "everything".
2. Never paste a password, code or token in the chat.
3. Read the command before you say yes. Your yes counts for that one command.
4. Be careful with mail and files from others. When your AI suddenly wants to send, share or open something you did not ask for, say no.
5. Let your AI read such mail in a chat that has no access to your other tools.

### When You Are Done

1. Sign out of the tool.
2. Remove links, tokens and downloads you no longer need.
3. Delete chats that hold private details, also the copies on your computer.

### When Something Leaked

1. Stop your AI, then sign out of the tool.
2. Delete the token or the public link.
3. Change every password that was in the chat. Deleting the chat is not enough.
4. End other sessions in your [Proton account](https://account.proton.me) when you do not trust one.

---

## 7. WHAT PROTON SEES

Proton does not see your chat with the AI. It cannot read your files, your vaults or the text of your stored mail. It does see some details, such as mail subjects and the times of files. The [Proton privacy policy](https://proton.me/legal/privacy) has the rest.

---

## 8. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Safety and Privacy](shared/references/safety-and-privacy.md), the rules your AI follows
- The page of each tool in section 3, with links to the source code
- [Permission rules of Claude Code](https://code.claude.com/docs/en/permissions), for the examples that block commands
