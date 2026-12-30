---
title: "Proton Mail Export: Privacy and Data Protection"
description: "What Proton can see when you use Proton Mail Export, what stays on your computer, what the tool reports and how to stay safe."
trigger_phrases:
  - "proton mail export privacy"
  - "proton mail export data protection"
  - "proton mail export telemetry"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Mail Export: Privacy and Data Protection

**A backup leaves the protection of Proton on purpose. From that moment, you look after it.**

---

## 1. OVERVIEW

- The backup is not encrypted. Anyone who can open the folder can read your mail.
- You sign in for one run. The source saves no password and no session.
- Anonymous statistics are on until you turn them off.
- They hold numbers, such as how many messages, and never their contents.

---

## 2. WHAT PROTON CAN SEE

| Data | Can Proton read it? |
|---|---|
| Text of a stored message | No, encrypted |
| Subject, sender, recipients, times, attachment names | Yes |
| Your backup folder | No, it stays on your computer |

---

## 3. WHAT IS ON YOUR COMPUTER

| What | Where | Encrypted? |
|---|---|---|
| Messages | EML files in the folder you name | No |
| Details and labels | JSON files beside them | No |
| Logs | `logs` in the output folder | No |
| Password and codes | Nowhere, only in memory during the run | Not saved |

---

## 4. WHAT THE TOOL REPORTS TO PROTON

The statistics hold the kind of task, how long it took, how many messages worked or failed, your type of plan and whether you used the default folder. Crash reports hold your system type and a hash of the name of your computer.

**Turn it off**

- Add `-k` to the command, or set `ET_TELEMETRY_OFF`.
- The statistics after sign-in also stop when they are off in your Proton account.
- Proton documents `-k` for statistics only. We found no setting that stops the crash reports.

---

## 5. HOW TO STAY SAFE

- Choose a folder on an encrypted disk before you start.
- Keep the backup out of folders that sync to another cloud.
- Type your password in the tool. The options `-p`, `-m` and `-t` leave it in your shell history.
- Opening the files in a mail app can load remote images, which tells the sender that you looked.
- What your agent reads also goes to the company behind that AI. Ask for the minimum, and see [Privacy across the Proton Suite](../PRIVACY.md).

---

## 6. CLEAN UP

There is no session to sign out of. Delete the backup folder and the log folder when you no longer need them, also from the trash and from other backups of your computer.

---

## 7. SOURCES

Checked on 30 December 2026. Proton's policies say what Proton promises. The source code shows what the tool does.

- [Proton Mail privacy policy](https://proton.me/mail/privacy-policy)
- [Mail Export support page](https://proton.me/support/proton-mail-export-tool)
- [Mail Export source](https://github.com/ProtonMail/proton-mail-export)
