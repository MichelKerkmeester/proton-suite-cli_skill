---
title: "Proton Mail Bridge: Privacy and Data Protection"
description: "What Proton can see when you use Proton Mail Bridge, what stays on your computer, what the tool reports and how to stay safe."
trigger_phrases:
  - "proton mail bridge privacy"
  - "proton mail bridge data protection"
  - "proton mail bridge telemetry"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Mail Bridge: Privacy and Data Protection

**Bridge decrypts your mail on your own computer. From there, your mail app and your disk decide how private it stays.**

---

## 1. OVERVIEW

- Proton cannot read your stored messages, but it does see subjects, addresses and times.
- Your password never leaves your computer, according to Proton.
- Bridge listens only to programs on the same computer.
- Your mail app keeps its own copy of your mail, and Proton does not protect that copy.
- Usage statistics and crash reports are on by default.

---

## 2. WHAT PROTON CAN SEE

| Data | Can Proton read it? |
|---|---|
| Text of a stored message | No, encrypted |
| Subject, sender, recipients, times, attachment names | Yes |
| A message to someone outside Proton | It leaves unencrypted, unless you use PGP, and is scanned for spam and viruses |
| Number of messages, storage used, last sign-in | Yes |

---

## 3. WHAT IS ON YOUR COMPUTER

| What | Where | Encrypted? |
|---|---|---|
| Accounts, tokens and the Bridge password | `vault.enc` in the settings folder | Encrypted, with the key in the password store of your system |
| Message cache | `gluon` in the data folder `protonmail/bridge-v3`, or the folder you chose | Encrypted |
| Index with subjects, senders and recipients | A database in that same data folder | No encryption found in the source |
| Mail in your mail app | Wherever that app keeps it | That is up to the app |
| Logs | The folder that `log-dir` shows | No |

Proton's [Bridge security page](https://proton.me/blog/bridge-security-model) says that message bodies are not kept on disk. The current source does keep an encrypted cache, so this page follows the source.

---

## 4. WHAT THE TOOL REPORTS TO PROTON

Usage statistics hold settings, such as the ports, the address mode, the number of accounts and your type of plan. Crash reports hold your system version and a hash of the name of your computer. The source keeps the two apart, and we found no normal setting that stops the crash reports.

**Turn it off**

- Type `telemetry disable` in the Bridge shell to stop the usage statistics.
- They also stop when statistics are off in your Proton account.

---

## 5. HOW TO STAY SAFE

- Read `info` yourself. It shows the Bridge password, which opens your whole mailbox on this computer.
- Leave `--log-imap` and `--log-smtp` off. They write your mail to the log as plain text.
- Encrypt your disk, because the index and your mail app hold readable details.
- A script that sends mail uses your real name and address, so check the recipient and the text.
- What your agent reads also goes to the company behind that AI. Ask for the minimum, and see [Privacy across the Proton Suite](../PRIVACY.md).

---

## 6. CLEAN UP

`delete` removes one account. `clear everything` resets Bridge on this computer. Mail in your mail app stays, so remove the account there too.

---

## 7. SOURCES

Checked on 30 December 2026. Proton's policies say what Proton promises. The source code shows what the tool does.

- [Proton Mail privacy policy](https://proton.me/mail/privacy-policy)
- [Bridge security model](https://proton.me/blog/bridge-security-model)
- [Bridge source](https://github.com/ProtonMail/proton-bridge)
- [Source of the mail cache](https://github.com/ProtonMail/gluon)
