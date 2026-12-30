---
title: "Proton Drive: Privacy and Data Protection"
description: "What Proton can see when you use Proton Drive, what stays on your computer, what the tool reports and how to stay safe."
trigger_phrases:
  - "proton drive privacy"
  - "proton drive data protection"
  - "proton drive telemetry"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Drive: Privacy and Data Protection

**Proton cannot open your files or read their names. A file is only as private as its share link and the computer you download it to.**

---

## 1. OVERVIEW

- File contents, file names, folder names and previews are end-to-end encrypted.
- Proton does see times, permissions, the encrypted size and which user uploaded a file.
- Your session sits in the password store of your system.
- Usage statistics and crash reports follow the setting in your Proton account.
- Trashed files and older versions stay until you delete them for good.

---

## 2. WHAT PROTON CAN SEE

| Data | Can Proton read it? |
|---|---|
| File contents | No, end-to-end encrypted |
| File names, folder names, previews | No, end-to-end encrypted |
| Size | Only the encrypted size |
| Creation and change times, permissions, uploader | Yes |
| A public link | Its creator, when it was made and last opened, and how often |
| The message in an invitation | Yes, it is sent as plain text |

---

## 3. WHAT IS ON YOUR COMPUTER

| What | Where | Encrypted? |
|---|---|---|
| Your session | Password store of your system, or `pass` | Protected by your system |
| Cache of keys and file details | `proton-drive-cli` in your cache folder | Encrypted |
| Log file | `proton-drive-cli` in your log folder | No, and it is detailed by default |
| Downloads and a takeout | The folder you name | No, ordinary files |

---

## 4. WHAT THE TOOL REPORTS TO PROTON

The source sends counts of uploads and downloads, kinds of errors and rough file sizes. Crash reports have local paths and web addresses removed. Both stop when statistics are off in your account, but crash reports are active for a moment at the start, before the tool knows your choice.

**Turn it off**

- Turn off usage diagnostics in your Proton account settings. The tool has no switch of its own.
- Set `PROTON_DRIVE_LOG_LEVEL=ERROR` for a shorter local log.

---

## 5. HOW TO STAY SAFE

- Give every public link an end date. Anyone with the link can open it.
- Do not type a link password on the command line, because your shell history keeps it. Set it in the Proton Drive app instead.
- Keep names and private details out of an invitation message. The option `--include-node-name` also sends the file name as plain text.
- Never use the `unsafe_file` setting. It saves your session as plain text.
- Keep downloads and takeouts on an encrypted disk.
- What your agent reads also goes to the company behind that AI. Ask for the minimum, and see [Privacy across the Proton Suite](../PRIVACY.md).

---

## 6. CLEAN UP

`proton-drive auth logout` clears the session and the cache. The log files stay, so delete that folder yourself. Empty the trash to remove deleted files for good.

---

## 7. SOURCES

Checked on 30 December 2026. Proton's policies say what Proton promises. The source code shows what the tool does.

- [Proton Drive privacy policy](https://proton.me/drive/privacy-policy)
- [Proton Drive security model](https://proton.me/blog/protondrive-security)
- [Drive CLI source](https://github.com/ProtonDriveApps/sdk/tree/main/cli)
