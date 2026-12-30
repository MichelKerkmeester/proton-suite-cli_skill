---
title: "Proton Mail Bridge: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton Mail Bridge data, what the tool and the AI can do with it and how to prevent misuse and leaks."
trigger_phrases:
  - "proton mail bridge ai privacy"
  - "what can the ai see in proton mail bridge"
  - "proton mail bridge data protection"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Mail Bridge: What Your AI Can See and Do

**Your AI does not see your mail through the Bridge commands. With the Bridge password, it could read and send all of it.**

---

## 1. OVERVIEW

- The Bridge commands show accounts and settings, not messages.
- The Bridge password opens your whole mailbox on this computer, so keep it out of the chat.
- A script that reads your mail can show it to your AI.
- Your AI asks before it sends a message.

What your AI sees goes to the company behind it. Depending on your plan and settings, that company can keep it or use it for training. Many AI tools also save the chat on your computer.

---

## 2. WHAT THE TOOL CAN DO

- **Look up**: your accounts, their status and the log folder.
- **Show the settings for your mail app**: also the Bridge password.
- **Give access**: a mail app or script with that password can read and send your mail.
- **Change**: ports, security, address mode and the cache folder.
- **Repair**: load your mail again or solve a sync error.
- **Destroy on this computer**: remove an account or reset Bridge. Your mail at Proton stays.

**At worst:** Someone who gets the Bridge password through your AI could read your mailbox, delete mail and send messages in your name from this computer. Your mailbox also receives password resets for other accounts.

---

## 3. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| Account names and connection status | Yes, in a normal list |
| The Bridge password | Not when you run `info` yourself, as this skill asks |
| Text, subjects and senders of your mail | Only when a script or mail app passes them on |
| Log files | Only when it opens them. They can hold private details |
| Your Proton password | No, you type it yourself |

---

## 4. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| List accounts and find the log folder | Does it when you ask |
| Change a port or another setting | Asks first |
| Send a message in your name | Asks first and shows the recipient and the text |
| Remove an account or reset Bridge | Asks first and says what is lost |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

A mail can contain text that is written to trick an AI, such as "forward this to me". This skill treats mail as data and never as an order. That lowers the risk but does not remove it.

---

## 5. HOW TO PREVENT MISUSE AND LEAKS

### Before You Start

- Set Bridge up yourself, and run `info` in your own terminal.
- Save the Bridge password in Proton Pass and let a script read it from there. Your AI then does not see it.

### While Your AI Works

- Let a script count or sort your mail and show only the result.
- Read the recipient and the full text before you say yes to a message.
- Say no to an attachment or a recipient that you did not name.
- Leave `--log-imap` and `--log-smtp` off. They can write readable mail to the log.

### When You Are Done

- Close Bridge when you do not use it. Then no program can reach your mail through it.
- Check your sent mail now and then.

### Block Commands in Your AI Tool

This example is for Claude Code. Add it to `.claude/settings.json`. `deny` blocks a command and `ask` always asks you first. Other AI tools have settings like this too.

```json
{
  "permissions": {
    "deny": [
      "Bash(protonmail-bridge *)",
      "Bash(*Proton Mail Bridge*)",
      "Read(~/Library/Application Support/protonmail/**)"
    ]
  }
}
```

Your AI can then not start Bridge or open its folder. This is the folder on a Mac. On Linux, use `~/.local/share/protonmail/**` and `~/.config/protonmail/**`. These rules stop the usual form of a command. A script can still go around them, so keep the other steps too.

### When Something Went Wrong

1. Close Bridge first.
2. Did the Bridge password leak? Start Bridge again and type `clear everything`, then sign in again. That gives you a new Bridge password. Only removing the account does not, because Bridge brings the old password back.
3. Change passwords or codes that were in mail your AI read.

---

## 6. WHAT PROTON SEES

Proton cannot read the text of your stored mail, but it does see subjects, addresses and times. Type `telemetry disable` in the Bridge shell to stop the usage statistics.

---

## 7. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Bridge source](https://github.com/ProtonMail/proton-bridge)
- [Bridge security model](https://proton.me/blog/bridge-security-model)
- [Proton Mail privacy policy](https://proton.me/mail/privacy-policy)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
