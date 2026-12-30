---
title: "Proton Mail Bridge: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton Mail Bridge data, what it can do with it and how to limit that."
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

## 2. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| Account names and connection status | Yes, in a normal list |
| The Bridge password | Not when you run `info` yourself, as this skill asks |
| Text, subjects and senders of your mail | Only when a script or mail app passes them on |
| Log files | Only when it opens them. They can hold private details |
| Your Proton password | No, you type it yourself |

---

## 3. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| List accounts and find the log folder | Does it when you ask |
| Change a port or another setting | Asks first |
| Send a message in your name | Asks first and shows the recipient and the text |
| Remove an account or reset Bridge | Asks first and says what is lost |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

A mail can contain text that is written to trick an AI, such as "forward this to me". This skill treats mail as data and never as an order. That lowers the risk but does not remove it.

---

## 4. HOW TO LIMIT IT

- Run `info` yourself in your own terminal, and never paste its output.
- Let a script read the Bridge password from Proton Pass, so your AI does not see it.
- Let a script count or sort your mail and show only the result.
- Leave `--log-imap` and `--log-smtp` off. They can write readable mail to the log.
- Close Bridge when you do not use it. Then no program can reach your mail through it.

---

## 5. WHAT PROTON SEES

Proton cannot read the text of your stored mail, but it does see subjects, addresses and times. Type `telemetry disable` in the Bridge shell to stop the usage statistics.

---

## 6. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Bridge source](https://github.com/ProtonMail/proton-bridge)
- [Bridge security model](https://proton.me/blog/bridge-security-model)
- [Proton Mail privacy policy](https://proton.me/mail/privacy-policy)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
