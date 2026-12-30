---
title: "Proton VPN CLI Packet"
description: "Run the official Proton VPN CLI on Linux for sign-in, connections, server choice and VPN settings with approval rules."
trigger_phrases:
  - "proton vpn cli"
  - "protonvpn"
  - "proton vpn on linux"
  - "connect proton vpn"
  - "proton vpn kill switch"
version: 1.0.1.0
---

# Proton VPN CLI Packet

This packet teaches an agent to use the official Proton VPN CLI on Linux. The source version is 1.2.0. The CLI is Linux only.

---

## 1. OVERVIEW

The official Proton VPN CLI connects a Linux machine to Proton VPN servers. It can sign in, show account and connection status, list countries and cities, select servers and change VPN settings. The CLI cannot run beside the Proton VPN GUI app and headless setups are not supported. On macOS or Windows use the Proton VPN app. No CLI command exists there.

---

## 2. QUICK START

1. On Debian or Ubuntu install the release package and `proton-vpn-gnome-desktop`. See the install guide for the download link, the SHA-256 digest and the exact commands.
2. Sign in from an interactive terminal with `protonvpn signin alex@example.com`. The operator types the password and any second factor.
3. Connect with `protonvpn connect`. Add `--country`, `--city`, `--p2p`, `--securecore`, `--tor` or `--random` to choose a server.
4. Check the result with `protonvpn status`.
5. Sign out with `protonvpn signout`. Sign-out ends an active VPN session, clears local credentials and resets settings.

---

## 3. APPROVAL AND SAFETY

The agent asks for a yes on the exact command before any Change or Access command. That covers sign-in, sign-out, connect, disconnect and every `config set` command. The agent warns before a connection change because it can cut a remote session such as SSH. The operator signs in and types all secrets. The agent never asks for or prints a password, 2FA code or security key PIN. Read the shared [safety and privacy rules](../shared/references/safety-and-privacy.md) before the first command.

---

## 4. LINKS

- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.
- [Packet skill](./SKILL.md)
- [Router](./ROUTER.md)
- [Command reference](./references/command-reference.md)
- [Install and auth](./references/install-and-auth.md)
- [Workflows](./references/vpn-workflows.md)
- [Troubleshooting](./references/troubleshooting.md)
- [Proton VPN support for Linux CLI](https://protonvpn.com/support/linux-cli)
- [Shared safety and privacy](../shared/references/safety-and-privacy.md)
- [Proton CLI landscape](../shared/references/cli-landscape.md)
