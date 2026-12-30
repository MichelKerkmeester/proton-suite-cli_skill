---
title: "Install the CLI on Linux"
description: "Install the Proton VPN CLI on Linux and verify the release package checksum."
trigger_phrases:
  - "Install the CLI on Linux"
  - "install proton vpn cli"
  - "proton vpn cli checksum"
  - "proton vpn debian ubuntu"
version: 1.0.1.0
---

# Install the CLI on Linux (sha256sum, dpkg, apt, protonvpn --help)

## 1. OVERVIEW

Install the Proton VPN CLI on Linux and verify the release package checksum.

The install flow covers Debian and Ubuntu steps, checksum verification, the Fedora and Arch guides and the help check after install.

---

## 2. HOW IT WORKS

### Debian And Ubuntu

The Proton support page gives these steps. Download `protonvpn-stable-release_1.0.10_all.deb` from the Proton VPN Debian repository directory. Run `sha256sum ./protonvpn-stable-release_1.0.10_all.deb` and compare the output with `c8a9fffb4ebdd63db08ce7f11c9b0ac394064ae6a210feb9ab63a0f7d8d060a7`. Do not install a file with a different digest.

Then install the release package and refresh the package index with `sudo dpkg -i ./protonvpn-stable-release_1.0.10_all.deb && sudo apt update`. Then install the desktop package with `sudo apt install proton-vpn-gnome-desktop`. This package installs the Proton VPN app and the CLI. The CLI still cannot run alongside the GUI app, so close the app before using `protonvpn`.

### Fedora, Arch And Checks

Fedora follows the Proton support guide for Fedora. Arch follows the Proton support guide for Arch. The source constants name `--help` and `-h` as help options. Run `protonvpn --help` to view the command list in the installed version.

### Risk And Approval

Installing with `sudo` is a Change to the machine. The agent shows the exact download digest and install commands and waits for a yes. Sign-in after install is Access and the operator runs `protonvpn signin alex@example.com` in an interactive terminal and types the password and second factor. The agent never asks for or types those values.

### Known Gaps

The Proton sources do not document an uninstall command for `proton-vpn-gnome-desktop` or the CLI. Use the Linux distribution's package management process and do not invent a removal command in this packet. The Proton sources do not document a version flag or a fixed exit code list.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Linux install steps, checksum, help check and sign-in handoff |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Install and sign-in workflow with approval points and result check |
| `cli-proton-vpn/references/command-reference.md` | Shared | Sign-in command syntax and risk class after install |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Install and platform messages and known documentation differences |
| `cli-proton-vpn/ROUTER.md` | Handler | `INSTALL_AUTH` and `PLATFORM_LIMITS` intent signals and resource maps |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and Linux only rule |
| `shared/references/safety-and-privacy.md` | Shared | Change and Access risk classes |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/install-and-sign-in.md](../../manual-testing-playbook/intent-routing/install-and-sign-in.md) | Manual playbook | Checks the install commands, the sudo yes gate and the operator sign-in handoff |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

---

## 4. SOURCE METADATA

- Group: Install And Platform
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `install-and-platform/install-on-linux.md`

Related references:
- [platform-limits.md](platform-limits.md) - Linux only rules, GUI and headless limits
- [sign-in.md](../account/sign-in.md) - operator sign-in after install
