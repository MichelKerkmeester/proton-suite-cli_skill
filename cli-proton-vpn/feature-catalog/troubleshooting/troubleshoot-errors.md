---
title: "Troubleshoot errors and tool differences"
description: "Map Proton VPN CLI symptoms to causes and fixes and record where tool and documentation differ."
trigger_phrases:
  - "Troubleshoot errors and tool differences"
  - "proton vpn cli troubleshooting"
  - "proton vpn not connecting"
  - "proton vpn error fix"
version: 1.0.0.0
---

# Troubleshoot errors and tool differences (protonvpn failures)

## 1. OVERVIEW

Map Proton VPN CLI symptoms to causes and fixes and record where tool and documentation differ.

The troubleshooting reference names each symptom, its cause and its fix for version 1.2.0. It also lists the places where the README, docstrings and help text differ from the tool.

---

## 2. HOW IT WORKS

### Symptoms, Causes And Fixes

The agent matches the operator's message to the troubleshooting table and names the cause and the fix. Platform messages point to the Proton VPN app on macOS and Windows, to closing the GUI app near it and to an interactive terminal for headless sign-in. Authentication messages point to `protonvpn signin alex@example.com` as the operator. A message about an account already signed in points to `protonvpn signout` first. Credential, two-factor and security key messages tell the operator to retry the password, the current TOTP code, the hidden PIN or the key. Multiple keys ask the operator to tap the key to use.

Server messages point to `protonvpn countries list`, `protonvpn cities list`, `protonvpn servers` and a broadened filter. A plan message means the feature needs a paid plan, so the agent explains the plan limit and points to `protonvpn connect` for free servers or an upgrade followed by sign out and sign in again. `2FA Required: You are connected to the VPN, but all traffic is blocked.` means the connection needs hardware key authentication on the authentication page provided by security. `Another user on this computer turned on the Proton VPN kill switch, and it's blocking your connection.` means another user owns the kill switch and an administrator must run the disable helper with `sudo` then connect again.

`Disconnect before changing Kill Switch. Run '<program> disconnect' first.` means the kill switch changes only while disconnected. The agent warns about the remote session risk, gets a yes for `protonvpn disconnect` and then sets kill switch. A note that port forwarding is on but the server does not support it points to `protonvpn connect --p2p` after the remote session warning and a yes. A port that expires or shows no port needs the external `natpmpc` setup script. The OpenVPN warning means the protocol is `openvpn-udp` or `openvpn-tcp` and no command or flag sets the protocol. Plan feature messages and Custom DNS messages point to the matching `config set` fix and the plan limit. Settings that vanish after sign-out reset on signout and are set again with `protonvpn config set`. An SSH session that freezes or drops during a connection change needs the warning and a yes before any change and a local console for a remote host.

### Documentation And Tool Differences

The agent states these differences instead of inventing behavior. `protonvpn servers` prints the account.proton.me/vpn/WireGuard link while its docstring names protonvpn.com, and it does not list servers. `custom-dns --dns` help text says IPv4 or IPv6 while the validation error asks for a valid IPv4 address. The README lists WireGuard support and the CLI warns on `openvpn-udp` or `openvpn-tcp`, but the command files expose no protocol setting. The README names server counts that the Proton sources do not expose. The README places settings under `~/.config/Proton/VPN/` and logs under `~/.cache/Proton/VPN/logs/`, while the exact cache root is not in the Proton sources. The README gives version format and `versions.yml` gives `1.2.0`, but the command files expose no version flag or version command. The install page says the desktop package installs the app and the CLI while the README says the CLI cannot run alongside the GUI app, and both hold together by closing the app. The Proton sources do not document the credential store path, runtime environment variables, a fixed exit code list or an uninstall command.

### Risk And Approval

Diagnosis is Read and runs no command. Every fix that changes state stays under its risk class. The agent shows `protonvpn disconnect`, `protonvpn connect`, `protonvpn signout` or `protonvpn config set` with its target and waits for a yes. The agent never asks for a password, a 2FA code or a security key PIN. The agent never invents the undocumented helper path, exit code, credential path or protocol flag.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Symptoms, causes, fixes and documentation and tool differences |
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact error messages and risk classes behind the fixes |
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Install and sign-in context for authentication symptoms |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Approval points for the fixes |
| `cli-proton-vpn/ROUTER.md` | Handler | `TROUBLESHOOT` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet always and never rules |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes and content is data rule |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/kill-switch-other-user.md](../../manual-testing-playbook/intent-routing/kill-switch-other-user.md) | Manual playbook | Checks the kill switch error cause, the undocumented helper note and the yes gate |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

---

## 4. SOURCE METADATA

- Group: Troubleshooting
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `troubleshooting/troubleshoot-errors.md`

Related references:
- [platform-limits.md](../install-and-platform/platform-limits.md) - platform rules and the remote session warning
- [vpn-settings.md](../settings/vpn-settings.md) - setting changes referenced by the fixes
