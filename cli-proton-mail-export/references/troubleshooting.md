---
title: Proton Mail Export Troubleshooting
description: Symptom, cause and fix for proton-mail-export-cli problems, including every place where the documentation differs from the source.
trigger_phrases:
  - "proton mail export error"
  - "proton mail export not working"
  - "proton-mail-export-cli flags"
  - "proton mail export login failed"
  - "proton mail export restore failed"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton Mail Export Troubleshooting

Match the symptom to a cause and a fix. Source behavior wins over the online support page whenever they differ.

---

## 1. OVERVIEW

### Purpose

Shows how to recover from common failures and records every gap between the online support page, the tool helper text and the source. Read [command-reference.md](./command-reference.md) for exact flags and exit codes.

### When to Use

- A command fails or exits with `1`.
- The operator sees a prompt or message that is not clear.
- A flag or environment variable does not do what the help text says.
- You need the online documentation differences before you trust a step.

### Boundaries

- **In scope**: symptoms, causes, fixes and documentation differences.
- **Out of scope**: normal tasks belong in [export-workflows.md](./export-workflows.md). Sign-in setup belongs in [install-and-auth.md](./install-and-auth.md).

---

## 2. DOCUMENTATION AND SOURCE DIFFERENCES

| Difference | What the source does | What to do |
|---|---|---|
| The online support page documents no flags. | The source has `-o`, `-d`, `-p`, `-m`, `-t`, `-u`, `-k` and `-h`. It also reads `ET_OPERATION`, `ET_DIR`, `ET_USER_EMAIL`, `ET_USER_PASSWORD`, `ET_USER_MAILBOX_PASSWORD`, `ET_TOTP_CODE` and `ET_TELEMETRY_OFF`. | Use this packet and the binary help. The online page alone is not a flag reference. |
| The help text names `ET_DIR` for backup and restore. | Only restore reads `ET_DIR`. Backup reads `-d` alone. | Use `-d` for backup. Use `-d` or `ET_DIR` for restore. |
| The online page does not mention telemetry. | Anonymous telemetry is on by default. `-k` or `ET_TELEMETRY_OFF` disables it. | Run with `-k` when the operator wants it off. |
| The online page does not list prompts or exit codes. | The source has fixed prompts, three input tries, three login tries, exit `0` and exit `1`. | Check [command-reference.md](./command-reference.md) before you script or report a run. |
| The default backup prompt shows `<output folder>/<account email>`. | When the operator answers Yes the source assigns `<output folder>` itself as the backup path. | Use `-d` when the exact folder matters. Tell the operator what the prompt means. |
| The help text for `-u, --user` misses a closing parenthesis. | The option still parses and works. | Ignore the typo. Use `-u` or `ET_USER_EMAIL` only for the account email. |

---

## 3. SIGN-IN AND SECRET PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `Failed to login: Max attempts reached` | Three failed login tries. | Check the account email and the secret type. Restart the command. Let the operator type every secret at the prompt. |
| `Failed to submit 2FA code` | The TOTP code was rejected or expired. | Let the operator type a fresh code from the authenticator app. Never use `-t` or `ET_TOTP_CODE`. |
| `Failed to set mailbox password` | Wrong mailbox password or two password mode mismatch. | Let the operator retype the mailbox password at the prompt. Never use `-m`. |
| The command waits at a URL and `Press ENTER to continue` | Human verification challenge. | Open the URL in a browser. Complete the challenge. Press ENTER in the terminal. |
| A secret appears in shell history or the process list | Someone used `-p`, `-m` or `-t`. | Treat the secret as exposed and replace it. Never use the secret flags again. |
| `Value can't be empty` repeated three times | Empty input at a prompt. | Enter a non-empty value. The source fails after three tries. |
| `Failed read value for '<label>'` | Three empty or invalid prompt entries. | Restart the command and supply valid values at the prompt. |

---

## 4. OPERATION AND PATH PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `Could not determine operation to perform (Backup)` | Uppercase or mistyped operation in `-o` or `ET_OPERATION`. | Use exact lowercase `backup` or `restore`. The interactive prompt accepts `b` or `r` in any case. |
| Backup ignores `ET_DIR` | The source reads `ET_DIR` for restore only. | Pass `-d "<folder>"` for backup. |
| Restore says `The specified path does not exist` or `The specified path is not a directory` | The backup path is missing or points at a file. | Enter an existing backup directory. A relative path typed at the prompt resolves against the output folder. |
| Backup says `Path is not a directory` | The export path points at a file. | Choose a directory path. |
| `Failed to create export directory` | The target folder could not be created. | Check the path and permissions. Choose another folder. A failure from `-d` returns exit `1`. |
| `Failed to access backup directory` | The restore path is unreadable or invalid. | Check the folder and its permissions. Use a full path when unsure of the relative base. |
| `Failed to get free space info` | The tool cannot read free space for the target. | Check the target exists and is readable. Choose another folder. |
| Restore with `-d "WorkBackup"` does not find a backup made with the same `-d` value | Backup puts a relative `-d` under the output folder. Restore uses it as given, from the current folder. | Pass the full path that backup printed in `Starting Export - Path=<path>`. |
| The backup lands in an unexpected folder | A relative `-d` path resolves against the output folder. | Use the full target path or check the default output folder in [command-reference.md](./command-reference.md). |

---

## 5. BACKUP AND RESTORE PROBLEMS

| Symptom | Cause | Fix |
|---|---|---|
| `This operation requires at least <N> MB of free space` | Expected size is larger than free space. | Free space or choose another disk. Answer No to abort with exit `0`. Answer Yes only with a new operator yes. |
| A backup stops on Ctrl+C | The source cancels the task and prints `Received Ctrl+C, exiting as soon as possible`. | Start a fresh backup. The tool cannot pause and resume. A partial backup is not documented as resumable. |
| Restore rejects a backup made by another tool | Restore takes only backups that `proton-mail-export-cli` made. | Make a new backup with this tool. |
| Restore exits `0` but `Failed imports` is not zero | The restore finished with some failed messages. | Report all four counts. Check the failed messages before you call the restore complete. |
| Restored messages appear twice | Restore adds messages to the live mailbox. | Tell the operator before a restore. Let the operator decide how to handle duplicates. |
| Anyone who can read the backup folder can read the mail | EML files and JSON metadata are not encrypted. | Store backups only on encrypted storage with restricted access. Remove copies from unencrypted disks and public cloud shares. |
| `The export tool is up to date` or a new version message appears | The source checks for a new version before login. | Ignore the message for a run. For an update, download from the official support page. |
| `Failed to create export task` appears during restore | The restore task could not start. | Check the path and sign-in state. Rerun once the cause is fixed. |

---

## 6. EXIT CODE AND UNEXPECTED ERROR CHECKS

| Symptom | Cause | Fix |
|---|---|---|
| Exit code `1` with no clear message | Login failure, input failure, path error, task failure or unexpected error. | Read the last message and the `Session Log` path printed by the run. Fix the named cause. |
| Exit code `0` after a prompt No | A backup prompt ended the run without a backup. | Check for `Export Finished`. If it is absent then no backup completed. |
| `The application ran into an unrecoverable error` | The source called its unrecoverable error handler. | Read the log in the output folder under `logs`. Report the failure. Do not retry blindly. |
| `Encountered unexpected error: <text>` | An uncaught error reached the main handler. | Report the text without secrets. Check the log. Fix the named cause before retry. |
| `Kill switch enabled.` | The library kill switch stopped the process. | Stop and report the message. Do not bypass it. |

---

## 7. RELATED RESOURCES

- [command-reference.md](./command-reference.md)
- [install-and-auth.md](./install-and-auth.md)
- [export-workflows.md](./export-workflows.md)
- [Proton Mail Export support page](https://proton.me/support/proton-mail-export-tool)
