---
title: "Proton VPN CLI: Feature Catalog"
description: "Feature inventory for the Proton VPN CLI packet on Linux, covering sign-in, account session, connection, server discovery, settings, install, platform limits and troubleshooting."
last_updated: "2026-12-30"
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "proton vpn cli"
  - "protonvpn"
  - "proton vpn feature catalog"
  - "Connect and monitor the VPN"
  - "protonvpn connect"
  - "protonvpn disconnect"
  - "protonvpn status"
  - "Discover servers and locations"
  - "protonvpn countries list"
  - "protonvpn cities list"
  - "protonvpn servers"
  - "Review and change VPN settings"
  - "protonvpn config list"
  - "protonvpn config set"
  - "proton vpn kill switch"
  - "netshield"
  - "Troubleshoot errors and tool differences"
  - "proton vpn cli troubleshooting"
  - "proton vpn not connecting"
  - "proton vpn error fix"
  - "privacy and data protection"
  - "proton vpn privacy"
  - "proton vpn ai access"
  - "what can the ai see"
---

# Proton VPN CLI: Feature Catalog

## Overview

The Proton VPN CLI connects a Linux machine to Proton VPN servers, lists countries and cities and manages the account, connection and settings from the terminal. An AI agent runs the CLI for the operator, who signs in personally and approves every change.

| Category | Features | Details |
|---|---|---|
| [Account](#account) | 2 | [features.md](features.md) |
| [Connection](#connection) | 1 | [features.md](features.md) |
| [Location discovery](#location-discovery) | 1 | [features.md](features.md) |
| [Settings](#settings) | 1 | [features.md](features.md) |
| [Install and platform](#install-and-platform) | 2 | [features.md](features.md) |
| [Troubleshooting](#troubleshooting) | 1 | [features.md](features.md) |
| [Privacy](#privacy) | 1 | [features.md](features.md) |

---

## Account

| Feature | What it does |
|---|---|
| [Sign in to Proton VPN](features.md#sign-in-to-proton-vpn) | Sign in with the operator's password and second factor in an interactive terminal while the agent never touches the secret. |
| [Manage the account session](features.md#manage-the-account-session) | Show the signed-in account name and sign out, which clears local credentials and resets settings. |

---

## Connection

| Feature | What it does |
|---|---|
| [Connect and monitor the VPN](features.md#connect-and-monitor-the-vpn) | Connect to a server by name or filter, disconnect and check the connection status. |

---

## Location discovery

| Feature | What it does |
|---|---|
| [Discover servers and locations](features.md#discover-servers-and-locations) | List countries and cities to pick a server and print the link to the full server list. |

---

## Settings

| Feature | What it does |
|---|---|
| [Review and change VPN settings](features.md#review-and-change-vpn-settings) | Show all VPN settings and change one setting such as NetShield, kill switch or custom DNS. |

---

## Install and platform

| Feature | What it does |
|---|---|
| [Install the CLI on Linux](features.md#install-the-cli-on-linux) | Install the Proton VPN CLI on Debian or Ubuntu with a checksum check, or follow the Fedora or Arch guide. |
| [Platform limits and session warning](features.md#platform-limits-and-session-warning) | State the Linux only rules, the GUI and headless limits and the warning before a connection change that can cut a remote session. |

---

## Troubleshooting

| Feature | What it does |
|---|---|
| [Troubleshoot errors and tool differences](features.md#troubleshoot-errors-and-tool-differences) | Map CLI error messages to causes and fixes and record where the tool and its documentation differ. |

---

## Privacy

| Feature | What it does |
|---|---|
| [Privacy and data protection](features.md#privacy-and-data-protection) | Explain what your AI can see and do with your Proton VPN data and how to limit that. |
