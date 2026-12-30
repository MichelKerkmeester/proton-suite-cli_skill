---
title: "Proton VPN CLI Workflows"
description: "Eight end-to-end Proton VPN CLI tasks from install and sign-in to connection changes, settings and sign-out with approval points."
trigger_phrases:
  - "proton vpn workflow"
  - "connect proton vpn workflow"
  - "change proton vpn settings"
  - "proton vpn sign out workflow"
  - "proton vpn server selection"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton VPN CLI Workflows

Open this when the operator wants a complete task rather than one command. Each workflow names the commands, the point where approval is asked and the check that proves the result.

---

## 1. OVERVIEW

### Purpose

Show complete Proton VPN CLI tasks with exact commands, approval points and result checks.

### When to Use

Open when the operator asks to install, sign in, connect, choose a server, change a setting, disconnect or sign out. Every workflow assumes Linux. On macOS or Windows stop and point to the Proton VPN app. The CLI cannot run beside the GUI app. Headless setups are not supported. Read commands run when requested. Every Change or Access command waits for a yes on the exact command after the risk is shown.

---

## 2. WORKFLOW 1: INSTALL AND SIGN IN ON DEBIAN OR UBUNTU

### Goal

Install the Proton VPN package and sign in as `alex@example.com`.

### Commands

1. Download `protonvpn-stable-release_1.0.10_all.deb` from the [Proton VPN Debian repository directory](https://repo.protonvpn.com/debian/dists/stable/main/binary-all/).
2. Run `sha256sum ./protonvpn-stable-release_1.0.10_all.deb` and compare the output with `c8a9fffb4ebdd63db08ce7f11c9b0ac394064ae6a210feb9ab63a0f7d8d060a7`.
3. Install the release package and the desktop package:

```bash
sudo dpkg -i ./protonvpn-stable-release_1.0.10_all.deb && sudo apt update
sudo apt install proton-vpn-gnome-desktop
```

4. Close the Proton VPN GUI app. The CLI cannot run beside it.
5. In an interactive terminal, run `protonvpn signin alex@example.com`. The operator types the password and any second factor. Add `--totp` to use an authenticator app or recovery code instead of a security key.

### Approval point

Installing with `sudo` is a Change to the machine. Show the exact commands and wait for a yes. `signin` is Access. The operator runs it and types the password, 2FA code and security key PIN. The agent never does. For Fedora follow the [Fedora CLI guide](https://protonvpn.com/support/cli-fedora). For Arch follow the [Arch guide](https://protonvpn.com/support/linux-vpn-arch).

### Result check

The sign-in output prints `Successfully signed in as '<account>'`. Run `protonvpn info` and check the account name. If the CLI asks for browser verification, the operator completes it and presses Enter.

---

## 3. WORKFLOW 2: CONNECT TO THE FASTEST SERVER

### Goal

Connect to the fastest available server with no filter.

### Commands

```bash
protonvpn connect
protonvpn status
```

### Approval point

`connect` is Change. Show the exact command. Warn that changing the connection can cut a remote session such as SSH. Wait for a yes. The connect command needs sign-in first.

### Result check

The connect output prints `Connected to <server> in <location>.` and the new IP address when available. `protonvpn status` prints `Status: Connected`, the server and location, load percentage and protocol. If the protocol is OpenVPN, the output also prints a warning that OpenVPN is not fully supported in the CLI.

---

## 4. WORKFLOW 3: CONNECT TO A COUNTRY OR CITY

### Goal

Pick a server in a named country or city.

### Commands

```bash
protonvpn countries list
protonvpn cities list US
protonvpn connect --country US
protonvpn status
```

For a city, use a quoted name such as `protonvpn connect --city "New York"`.

### Approval point

`countries list` and `cities list` are Read and run when requested. `connect` is Change. Show the exact country or city, warn that the connection change can cut a remote session such as SSH and wait for a yes. Country and city selection need a paid plan. A free account returns a usage error that explains the limit.

### Result check

`protonvpn status` prints the server and its location. The location shows the city and country when the server has a city. If the server list is expired, the CLI prints an update message before the output.

---

## 5. WORKFLOW 4: CONNECT WITH SECURE CORE, TOR OR P2P

### Goal

Use a server feature or a specific server ID.

### Commands

```bash
protonvpn connect --securecore
protonvpn connect --tor
protonvpn connect --country IT --p2p
protonvpn connect IT#23
protonvpn status
```

To find server IDs, run `protonvpn servers`. It prints a link to [account.proton.me/vpn/WireGuard](https://account.proton.me/vpn/WireGuard) and does not print a list.

### Approval point

Each `connect` command is Change. Show the exact command and filter, warn that the connection change can cut a remote session such as SSH and wait for a yes. Secure Core, Tor, P2P and server ID selection need a paid plan. A free account returns a usage error.

### Result check

The connect output names the server and location. For a Secure Core server, the location names the city and the entry country. For P2P with port forwarding on, the output points to the [port forwarding setup guide](https://protonvpn.com/support/port-forwarding-manual-setup#linux). `protonvpn status` confirms the server, load and protocol.

---

## 6. WORKFLOW 5: REVIEW AND CHANGE VPN SETTINGS

### Goal

Read the current settings and change a few safe settings.

### Commands

```bash
protonvpn config list
protonvpn config set netshield malware-ads-trackers
protonvpn config set kill-switch standard
protonvpn config set custom-dns on --dns 1.1.1.1
protonvpn config set ipv6 on
protonvpn config list
```

`kill-switch` can only change while disconnected. If connected, first show `protonvpn disconnect` with the remote session warning and wait for a yes. Settings that need a new connection, such as `custom-dns` and `ipv6`, print a restart message when connected. Show a new `protonvpn connect` command with the remote session warning and wait for a yes.

### Approval point

`config list` is Read and runs when requested. Every `config set` command is Change. Show the exact setting and value and wait for a yes. NetShield, Custom DNS and port forwarding need a paid plan. A free account returns a plan limit error.

### Result check

The final `protonvpn config list` shows the new values. A setting change from connected output prints a message that a new VPN connection is needed. Sign-out resets settings, so set them again after sign-in.

---

## 7. WORKFLOW 6: DISCONNECT FROM THE VPN

### Goal

End the active VPN connection and restore the network configuration.

### Commands

```bash
protonvpn status
protonvpn disconnect
protonvpn status
```

### Approval point

`disconnect` is Change. Show the exact command. Warn that ending the connection can cut a remote session such as SSH and wait for a yes.

### Result check

The disconnect output prints `Disconnected.` The final `protonvpn status` prints `Status: Disconnected`.

---

## 8. WORKFLOW 7: SIGN OUT AND SWITCH ACCOUNT

### Goal

Sign out of one Proton account and sign in to another.

### Commands

```bash
protonvpn signout
protonvpn signin alex@example.com
protonvpn info
protonvpn config list
```

### Approval point

`signout` is Change. Show the exact command. Warn that it ends an active VPN connection and can cut a remote session such as SSH. Tell the operator that settings reset on signout. Wait for a yes. `signin` is Access and the operator types the password and second factor.

### Result check

If connected, sign-out prints `VPN connection terminated and you've been successfully signed out.` Otherwise it prints `You have been successfully signed out.` After sign-in, `protonvpn info` prints the new account name. `protonvpn config list` shows the settings after the reset.

---

## 9. WORKFLOW 8: FIND A SERVER ID AND CONNECT TO IT

### Goal

Find a server ID on the Proton account page and connect to that server.

### Commands

```bash
protonvpn servers
protonvpn connect IT#23
protonvpn status
```

Open the link that `protonvpn servers` prints, [account.proton.me/vpn/WireGuard](https://account.proton.me/vpn/WireGuard), to see server details and server IDs.

### Approval point

`servers` is Read and runs when requested. `connect IT#23` is Change. Show the exact server ID, warn that the connection change can cut a remote session such as SSH and wait for a yes. Server ID selection needs a paid plan. A free account returns a usage error.

### Result check

The connect output prints `Connected to IT#23 in <location>.` `protonvpn status` prints the server name, location, load and protocol. An invalid ID returns `Invalid server ID '<id>'. Please use a valid server ID from the server list.`

---

## 10. RELATED RESOURCES

- [`../SKILL.md`](../SKILL.md): packet rules and approval flow.
- [`command-reference.md`](./command-reference.md): every command and flag with its risk class.
- [`install-and-auth.md`](./install-and-auth.md): Linux install, checksum, sign-in and sign-out.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes, fixes and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
