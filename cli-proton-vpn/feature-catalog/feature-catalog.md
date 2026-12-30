---
title: "Proton VPN CLI: Feature Catalog"
description: "Feature inventory for the Proton VPN CLI packet on Linux, covering sign-in, account session, connection, server discovery, settings, install, platform limits and troubleshooting."
trigger_phrases:
  - "proton vpn cli"
  - "protonvpn"
  - "proton vpn feature catalog"
last_updated: "2026-12-30"
version: 1.0.0.0
---

# Proton VPN CLI: Feature Catalog

This document combines the current feature inventory for the `cli-proton-vpn` system into a single reference. The root catalog acts as the system-level directory: it summarizes each capability area, describes what the system does today and points to the per-feature files that carry the deeper implementation and validation anchors.

---

## 1. OVERVIEW

Use this catalog as the canonical inventory for the live `cli-proton-vpn` feature surface. The numbered sections below group the system by capability area so readers can move from a top-level summary into per-feature reference files without losing implementation or validation context. The CLI runs on Linux only and every Change or Access command waits for a yes on the exact command.

---

## 2. ACCOUNT

### Sign in to Proton VPN

#### Description

Sign in to the Proton VPN CLI as the operator with hidden password input and a second factor.

#### Current Reality

`protonvpn signin` is Access and the operator runs it in an interactive terminal. The agent never asks for or types the password, a 2FA code or a security key PIN.

#### Source Files

See [`account/sign-in.md`](account/sign-in.md) for full implementation and test file listings.

---

### Manage the account session

#### Description

Show the signed-in account name and sign out with local credential clearing and a settings reset.

#### Current Reality

`protonvpn info` is Read and prints the account name. `protonvpn signout` is Change, ends an active connection, clears local credentials and resets settings.

#### Source Files

See [`account/account-session.md`](account/account-session.md) for full implementation and test file listings.

---

## 3. CONNECTION

### Connect and monitor the VPN

#### Description

Connect to a Proton VPN server by choice or filter, disconnect and check connection status.

#### Current Reality

`connect`, `disconnect` and `status` are the connection surface. Connection changes are Change, warn about cutting a remote session such as SSH and wait for a yes. `status` is Read.

#### Source Files

See [`connection/connect-and-monitor.md`](connection/connect-and-monitor.md) for full implementation and test file listings.

---

## 4. LOCATION DISCOVERY

### Discover servers and locations

#### Description

List countries and cities for server choice and print the link to the full server list.

#### Current Reality

`countries list`, `cities list` and `servers` are Read. The country and city lists need sign-in for the complete data. `servers` prints a link and does not list servers.

#### Source Files

See [`location-discovery/discover-servers.md`](location-discovery/discover-servers.md) for full implementation and test file listings.

---

## 5. SETTINGS

### Review and change VPN settings

#### Description

Show every VPN setting and change one setting such as NetShield, kill switch or custom DNS.

#### Current Reality

`config list` is Read and `config set` is Change. Each change waits for a yes on the exact setting and value. Settings reset on signout and some need a new connection or a paid plan.

#### Source Files

See [`settings/vpn-settings.md`](settings/vpn-settings.md) for full implementation and test file listings.

---

## 6. INSTALL AND PLATFORM

### Install the CLI on Linux

#### Description

Install the Proton VPN CLI on Linux and verify the release package checksum.

#### Current Reality

The Debian and Ubuntu steps check the release package digest and install the desktop package with `sudo`. The CLI cannot run beside the GUI app. Fedora and Arch follow their Proton guides.

#### Source Files

See [`install-and-platform/install-on-linux.md`](install-and-platform/install-on-linux.md) for full implementation and test file listings.

---

### Platform limits and session warning

#### Description

State the Linux only rules, the GUI and headless limits and the remote session warning.

#### Current Reality

The CLI runs on Linux only. macOS and Windows point to the Proton VPN app. The CLI cannot run beside the GUI app, headless setups are not supported and connection changes can cut a remote session.

#### Source Files

See [`install-and-platform/platform-limits.md`](install-and-platform/platform-limits.md) for full implementation and test file listings.

---

## 7. TROUBLESHOOTING

### Troubleshoot errors and tool differences

#### Description

Map Proton VPN CLI symptoms to causes and fixes and record where tool and documentation differ.

#### Current Reality

The troubleshooting reference holds symptoms, causes and fixes for version 1.2.0 and the known documentation differences. The agent names the cause, does not invent an undocumented helper path or flag and keeps every fix under its risk class.

#### Source Files

See [`troubleshooting/troubleshoot-errors.md`](troubleshooting/troubleshoot-errors.md) for full implementation and test file listings.

---

## 8. PRIVACY

### Privacy and data protection

#### Description

Explains what Proton can see when you use Proton VPN, what stays on your computer and what the tool reports.

#### Current Reality

A privacy question loads the privacy page of this packet. It tells apart what Proton promises in its policy and what the source code shows.

#### Source Files

See [`privacy/privacy-and-data-protection.md`](privacy/privacy-and-data-protection.md) for the full behaviour and its sources.
