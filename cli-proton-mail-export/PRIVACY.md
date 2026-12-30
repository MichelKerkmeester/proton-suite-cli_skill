---
title: "Proton Mail Export: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton Mail Export data, what it can do with it and how to limit that."
trigger_phrases:
  - "proton mail export ai privacy"
  - "what can the ai see in proton mail export"
  - "proton mail export data protection"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Mail Export: What Your AI Can See and Do

**During the backup, your AI sees only the progress. Afterwards your whole mailbox is readable on your computer, also for your AI.**

---

## 1. OVERVIEW

- The tool shows the folder and the progress, not your messages.
- The backup is not encrypted, so your AI can open every mail in that folder.
- Your AI has no lasting access to your account. The sign-in ends with the run.
- Your AI asks before it makes or restores a backup.

What your AI sees goes to the company behind it. Depending on your plan and settings, that company can keep it or use it for training. Many AI tools also save the chat on your computer.

---

## 2. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| Your account name, the folder and the progress | Yes, during the run |
| Your messages | Not during the run. Afterwards your AI can open the files |
| Subjects, senders and labels | The same, they are in the files too |
| The log file | Only when it opens it to solve a problem |
| Your password and codes | No, you type them in the tool |

---

## 3. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| Check a finished backup | Does it when you ask |
| Make a backup | Asks first and names the folder |
| Restore a backup | Asks first, because it adds mail to your live mailbox |
| Delete mail in your account | Cannot, the tool has no command for that |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

A mail can contain text that is written to trick an AI. This skill treats mail as data and never as an order. That lowers the risk but does not remove it.

---

## 4. HOW TO LIMIT IT

- Save the backup in a folder that your AI cannot open, on an encrypted disk.
- Run the sign-in in your own terminal, so your password and codes never reach the chat.
- Want to know who writes to you? Let a script list only the senders, so the messages stay out of the chat.
- Delete the backup when you no longer need it, also from the trash.

---

## 5. WHAT PROTON SEES

Proton cannot read the text of your stored mail, but it does see subjects, addresses and times. Add `-k` to turn off the anonymous statistics of this tool.

---

## 6. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Mail Export source](https://github.com/ProtonMail/proton-mail-export)
- [Mail Export support page](https://proton.me/support/proton-mail-export-tool)
- [Proton Mail privacy policy](https://proton.me/mail/privacy-policy)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
