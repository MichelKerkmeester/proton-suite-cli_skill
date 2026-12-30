---
title: "Install and verify the tool"
description: "Download the official proton-mail-export-cli archive for your system and verify it before use."
trigger_phrases:
  - "install and verify the tool"
  - "install proton mail export"
  - "proton-mail-export-cli download"
version: 1.0.0.0
---

# Install and verify the tool (proton-mail-export-cli install)

## 1. OVERVIEW

Download the official `proton-mail-export-cli` archive for your system and verify it before use.

The support page lists the supported systems and official downloads. The source and support page list no checksum value and no installer command.

---

## 2. HOW IT WORKS

The support page says the tool is available for everyone. The supported systems are Windows 10, macOS 10.15 on Intel, macOS 11.0 on Apple Silicon and Ubuntu 20.04.

### Official downloads

| System | Archive | Link |
|---|---|---|
| macOS | `proton-mail-export-cli-macos.zip` | [Download macOS archive](https://proton.me/download/export-tool/proton-mail-export-cli-macos.zip) |
| Linux | `proton-mail-export-cli-linux_x86_64.tar.gz` | [Download Linux archive](https://proton.me/download/export-tool/proton-mail-export-cli-linux_x86_64.tar.gz) |
| Windows | `proton-mail-export-cli-windows_x86_64.zip` | [Download Windows archive](https://proton.me/download/export-tool/proton-mail-export-cli-windows_x86_64.zip) |

The Proton sources do not describe the archive contents, an installer or a package manager command. Extract the archive with your system archive tool and use the binary named `proton-mail-export-cli`.

### Checksum check

The source and the support page list no checksum value. Do not invent one. Get the official SHA-256 value from Proton and compare it with the local file before you extract it.

macOS: `shasum -a 256 proton-mail-export-cli-macos.zip`

Ubuntu: `sha256sum proton-mail-export-cli-linux_x86_64.tar.gz`

Windows PowerShell: `Get-FileHash .\proton-mail-export-cli-windows_x86_64.zip -Algorithm SHA256`

Treat a missing official checksum as a risk to report to the operator. Verify the download came from the official Proton link above.

### First run and uninstall

Run `proton-mail-export-cli --help` after install. This is a Read command and confirms the installed flags. The operator types every sign-in secret at the prompts.

The tool ships no installer or uninstall command. Remove the binary you placed on the system. Review the default output folder and any backup folders you chose. Remove logs only after you confirm you no longer need them. Move or keep backups before you remove their folder, because a backup is mail data, not program data. Confirm no export process is still running before you remove files.

### Known gaps

No checksum value is published. No installer, package manager command or uninstall command is described. No persistent login or sign-out command exists.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-mail-export/references/install-and-auth.md` | Shared | Supported systems, downloads, checksum commands and uninstall steps |
| `cli-proton-mail-export/references/command-reference.md` | Shared | `--help` behavior and default folders |
| `cli-proton-mail-export/SKILL.md` | Shared | Install and sign-in activation triggers and rules |
| `shared/references/safety-and-privacy.md` | Shared | Secret handling and file placement rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-mail-export/manual-testing-playbook/routing/install-and-sign-in.md` | Manual playbook | INSTALL_AUTH scenario that checks install and sign-in guidance |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links agree |

---

## 4. SOURCE METADATA

- Group: Tool and Install
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `tool-and-install/install-and-verify.md`

Related references:
- [help-version-logs-and-folders.md](help-version-logs-and-folders.md) - help output, version check, logs and default folders
- [terminal-sign-in-prompts.md](../sign-in-and-access/terminal-sign-in-prompts.md) - sign-in prompts and attempts
- [secret-options-never-used.md](../sign-in-and-access/secret-options-never-used.md) - forbidden secret flags and variables
