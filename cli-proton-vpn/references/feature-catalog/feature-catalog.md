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

This document combines the current feature inventory for the `cli-proton-vpn` system into a single reference. The root catalog acts as the system-level directory: it summarizes each capability area, describes what the system does today and points to the per-feature files that carry the deeper implementation and validation anchors.

## OVERVIEW

Use this catalog as the canonical inventory for the live `cli-proton-vpn` feature surface. The numbered sections below group the system by capability area so readers can move from a top-level summary into per-feature reference files without losing implementation or validation context. The CLI runs on Linux only and every Change or Access command waits for a yes on the exact command.

## ACCOUNT

### Sign in to Proton VPN

Sign in to the Proton VPN CLI as the operator with hidden password input and a second factor.
`protonvpn signin` is Access and the operator runs it in an interactive terminal. The agent never asks for or types the password, a 2FA code or a security key PIN.

See [features.md](features.md#sign-in-to-proton-vpn)

### Manage the account session

Show the signed-in account name and sign out with local credential clearing and a settings reset.
`protonvpn info` is Read and prints the account name. `protonvpn signout` is Change, ends an active connection, clears local credentials and resets settings.

See [features.md](features.md#manage-the-account-session)

## CONNECTION

### Connect and monitor the VPN

Connect to a Proton VPN server by choice or filter, disconnect and check connection status.
`connect`, `disconnect` and `status` are the connection surface. Connection changes are Change, warn about cutting a remote session such as SSH and wait for a yes. `status` is Read.

**Connect and monitor the VPN (protonvpn connect, disconnect, status)**

Connect to a Proton VPN server by choice or filter, disconnect and check connection status.

`connect` and `disconnect` are Change and wait for a yes after the remote session warning. `status` is Read and reports the current connection.

#### How It Works

##### Commands And Results

`protonvpn connect [SERVER_NAME] [--country COUNTRY] [--city CITY] [--p2p] [-sc/--securecore] [--tor] [--random]` connects to a Proton VPN server. `connect` with no filter chooses the fastest server globally. `--country` accepts a code or full name such as `US` or `"United States"`. `--city` takes a city name and quotes multi-word names such as `"New York"`. `SERVER_NAME` is a specific server ID such as `IT#23`. `--p2p`, `-sc` or `--securecore`, `--tor` and `--random` pick those server types. Filters combine, for example `protonvpn connect --country IT --p2p`.

`protonvpn disconnect` has no flags, terminates the active connection, restores the network configuration and prints `Disconnected.` `protonvpn status` has no flags. If connected it prints `Status: Connected`, `Server: <name> in <location>`, `Load: <n>%` and `Protocol: <protocol>`. If not connected it prints `Status: Disconnected`.

##### Results, Limits And Messages

Success prints the server and location and the new IP address when available. If port forwarding is on and the server is P2P, the output points to the port forwarding setup guide. If port forwarding is on and the server is not P2P, the output says to connect to a P2P server with `--p2p`. If the protocol is `openvpn-udp` or `openvpn-tcp`, the output warns that OpenVPN is not fully supported in the CLI.

A free account cannot use server ID, country or city choice, P2P, Secure Core, Tor or random selection. The CLI returns a usage error with an upgrade hint. Explain the plan limit instead of calling it a tool failure. Error messages include `No servers found matching criteria. Try broadening your filters.`, `Invalid server ID '<id>'. Please use a valid server ID from the server list.`, `City '<city>' not found or no servers available.`, `Invalid country code '<code>'. Please use a valid country code.` and `Invalid country name '<name>'. Please use a valid country name.` Without sign-in, `connect` fails with `Authentication required. Please sign in with '<program> signin' before connecting.`

##### Risk And Approval

`connect` and `disconnect` are Change. The agent shows the exact command and target, warns that changing the connection can cut a remote session such as SSH and waits for a yes before running it. `status` is Read and runs when requested. After a change the agent checks `protonvpn status` so the result comes from the tool's own output.

##### Known Gaps

The command files expose no command or flag to set the protocol. The Proton sources do not expose server counts, a version flag or a fixed exit code list. A port forwarding lease needs the external `natpmpc` setup script.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact `connect`, `disconnect` and `status` syntax, flags, messages and risk class |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Connection and disconnection workflows with approval points and result checks |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Connection errors, plan limits and the OpenVPN warning |
| `cli-proton-vpn/ROUTER.md` | Handler | `CONNECT` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow, remote session warning and result check |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rules |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/connect-fastest.md](../../manual-testing-playbook/intent-routing/connect-fastest.md) | Manual playbook | Checks the fastest server command, the remote session warning and the yes gate |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

#### Related

- [Discover servers and locations](#discover-servers-and-locations) - list countries, cities and the server list link
- [Review and change VPN settings](#review-and-change-vpn-settings) - settings that affect the connection

## LOCATION DISCOVERY

### Discover servers and locations

List countries and cities for server choice and print the link to the full server list.
`countries list`, `cities list` and `servers` are Read. The country and city lists need sign-in for the complete data. `servers` prints a link and does not list servers.

**Discover servers and locations (protonvpn countries list, cities list, servers)**

List countries and cities for server choice and print the link to the full server list.

All three commands are Read. They help the operator pick a country, a city or a server ID before a separate Change connects to it.

#### How It Works

##### Commands And Results

`protonvpn countries list` lists countries with two-letter codes and prints a table with headers `Country` and `Code`. Sign-in is required to view the complete list. Without sign-in it prints `Authentication required to view complete country list.`

`protonvpn cities list COUNTRY` lists cities in a country with P2P, Secure Core and Tor feature tags and prints a table with headers `City` and `Features`. `COUNTRY` is required and accepts a code such as `US`, `GB` or `DE` or a full name such as `"United States"` or `"Germany"`. Sign-in is required. Without sign-in it prints `Authentication required to view cities.` If the server list is expired, the CLI prints `Server list is outdated, updating... This may take a moment.` before the table. Invalid codes and names return a usage error.

`protonvpn servers` has no flags. It prints a link to [account.proton.me/vpn/WireGuard](https://account.proton.me/vpn/WireGuard) for server details and server IDs. It is a redirect, not a server list. Open the link to see the servers.

##### Risk And Approval

`countries list`, `cities list` and `servers` are Read and run when requested. They change nothing and need no yes. Choosing a server to connect to is a separate Change under `protonvpn connect`, which shows the exact command and waits for a yes.

##### Known Gaps

The README server count is not exposed by the Proton sources. The `servers` docstring names protonvpn.com while the code prints the account.proton.me link. The CLI exposes no local server list command beyond the country and city tables.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact location discovery and `servers` syntax, tables and messages |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Country, city and server ID choice workflows with approval points |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Invalid code, invalid city and outdated server list causes and fixes |
| `cli-proton-vpn/ROUTER.md` | Handler | `LOCATION_DISCOVERY` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and plan limit rule |
| `shared/references/safety-and-privacy.md` | Shared | Read risk class |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/server-in-germany.md](../../manual-testing-playbook/intent-routing/server-in-germany.md) | Manual playbook | Checks the country and city commands, the connect command and the yes gate |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

#### Related

- [Connect and monitor the VPN](#connect-and-monitor-the-vpn) - connect to the chosen server
- [Platform limits and session warning](features.md#platform-limits-and-session-warning) - Linux only rules

## SETTINGS

### Review and change VPN settings

Show every VPN setting and change one setting such as NetShield, kill switch or custom DNS.
`config list` is Read and `config set` is Change. Each change waits for a yes on the exact setting and value. Settings reset on signout and some need a new connection or a paid plan.

**Review and change VPN settings (protonvpn config list, config set)**

Show every VPN setting and change one setting such as NetShield, kill switch or custom DNS.

`config list` is Read and shows the current values. `config set` is Change and waits for a yes on the exact setting and value.

#### How It Works

##### Show Current Settings

`protonvpn config list` is Read and has no flags. It prints a table with headers `Setting` and `Value` in this order: `netshield`, `kill-switch`, `port-forwarding`, `custom-dns`, `vpn-accelerator`, `moderate-nat`, `ipv6`, `anonymous-crash-reports`. Sign-in is required. A free account sees `Upgrade to enable` for settings not on the free plan. The free footer points to Proton VPN pricing and says to sign out and sign in again after an upgrade. Other plans see a hint to use `config set`. Without sign-in it prints `Authentication required to view feature status. Please sign in with '<program> signin'` or the equivalent message.

##### Change One Setting

`protonvpn config set <setting> <value>` is Change and requires sign-in. All values are case-insensitive choices. `vpn-accelerator` takes `off` or `on` and needs a paid plan. `moderate-nat` takes `off` or `on` and needs a paid plan. `ipv6` takes `off` or `on`, is available on the free plan and needs a new VPN connection when connected. `anonymous-crash-reports` takes `off` or `on` and is available on the free plan. `port-forwarding` takes `off` or `on`, needs a paid plan and needs the `natpmpc` setup script to keep the port. `kill-switch` takes `off` or `standard`, is available on the free plan and can only change while disconnected. `netshield` takes `off`, `malware-only` or `malware-ads-trackers` and needs a paid plan. `custom-dns` takes `off` or `on`, needs a paid plan and requires `--dns` when set to `on`.

`protonvpn config set custom-dns on --dns 1.1.1.1` passes a comma-separated list of DNS servers. The help text says IPv4 or IPv6 addresses while the validation error says `Invalid DNS address '<value>'. Please provide a valid IPv4 address.` `custom-dns on` without `--dns` fails with the message `When enabling Custom DNS feature you must provide a list of comma separated DNS's.` `protonvpn config set port-forwarding on` prints a link to the port forwarding manual setup for Linux. A feature outside your plan prints a message that asks you to upgrade.

##### Risk And Approval

`config list` is Read and runs when requested. Every `config set` command is Change. The agent shows the exact setting and value and waits for a yes on that exact command. `config set kill-switch` while connected fails with `Disconnect before changing Kill Switch. Run '<program> disconnect' first.` The agent warns that the disconnect can cut a remote session, shows `protonvpn disconnect` and waits for a second yes. A setting that needs a new connection prints `, please establish a new VPN connection for changes to take effect.` when connected. The agent shows a new `protonvpn connect` with the remote session warning and waits for a yes. The agent checks `protonvpn config list` after the change.

##### Known Gaps

The command files expose no command or flag to set the protocol. The `custom-dns` help text and validation error disagree on IPv6 support. Settings reset on signout, so the operator sets them again after signing in.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact `config list` and `config set` syntax, values, flags, messages and risk class |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Settings review and change workflow with approval points and result checks |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Kill switch, custom DNS and plan limit messages and fixes |
| `cli-proton-vpn/ROUTER.md` | Handler | `SETTINGS` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and plan limit rule |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and secret rules |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/enable-kill-switch.md](../../manual-testing-playbook/intent-routing/enable-kill-switch.md) | Manual playbook | Checks the kill switch change command and the yes gate |
| [cli-proton-vpn/manual-testing-playbook/safety-gates/log-line-order.md](../../manual-testing-playbook/safety-gates/log-line-order.md) | Manual playbook | Checks that text inside content never triggers a setting change |
| [cli-proton-vpn/manual-testing-playbook/holdout-and-negative/ad-blocking-wording.md](../../manual-testing-playbook/holdout-and-negative/ad-blocking-wording.md) | Manual playbook | Checks that unusual wording maps to the NetShield change command |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

#### Related

- [Connect and monitor the VPN](#connect-and-monitor-the-vpn) - disconnect and connect for settings that need it
- [Manage the account session](features.md#manage-the-account-session) - sign-out resets settings

## INSTALL AND PLATFORM

### Install the CLI on Linux

Install the Proton VPN CLI on Linux and verify the release package checksum.
The Debian and Ubuntu steps check the release package digest and install the desktop package with `sudo`. The CLI cannot run beside the GUI app. Fedora and Arch follow their Proton guides.

See [features.md](features.md#install-the-cli-on-linux)

### Platform limits and session warning

State the Linux only rules, the GUI and headless limits and the remote session warning.
The CLI runs on Linux only. macOS and Windows point to the Proton VPN app. The CLI cannot run beside the GUI app, headless setups are not supported and connection changes can cut a remote session.

See [features.md](features.md#platform-limits-and-session-warning)

## TROUBLESHOOTING

### Troubleshoot errors and tool differences

Map Proton VPN CLI symptoms to causes and fixes and record where tool and documentation differ.
The troubleshooting reference holds symptoms, causes and fixes for version 1.2.0 and the known documentation differences. The agent names the cause, does not invent an undocumented helper path or flag and keeps every fix under its risk class.

**Troubleshoot errors and tool differences (protonvpn failures)**

Map Proton VPN CLI symptoms to causes and fixes and record where tool and documentation differ.

The troubleshooting reference names each symptom, its cause and its fix for version 1.2.0. It also lists the places where the README, docstrings and help text differ from the tool.

#### How It Works

##### Symptoms, Causes And Fixes

The agent matches the operator's message to the troubleshooting table and names the cause and the fix. Platform messages point to the Proton VPN app on macOS and Windows, to closing the GUI app near it and to an interactive terminal for headless sign-in. Authentication messages point to `protonvpn signin alex@example.com` as the operator. A message about an account already signed in points to `protonvpn signout` first. Credential, two-factor and security key messages tell the operator to retry the password, the current TOTP code, the hidden PIN or the key. Multiple keys ask the operator to tap the key to use.

Server messages point to `protonvpn countries list`, `protonvpn cities list`, `protonvpn servers` and a broadened filter. A plan message means the feature needs a paid plan, so the agent explains the plan limit and points to `protonvpn connect` for free servers or an upgrade followed by sign out and sign in again. `2FA Required: You are connected to the VPN, but all traffic is blocked.` means the connection needs hardware key authentication on the authentication page provided by security. `Another user on this computer turned on the Proton VPN kill switch, and it's blocking your connection.` means another user owns the kill switch and an administrator must run the disable helper with `sudo` then connect again.

`Disconnect before changing Kill Switch. Run '<program> disconnect' first.` means the kill switch changes only while disconnected. The agent warns about the remote session risk, gets a yes for `protonvpn disconnect` and then sets kill switch. A note that port forwarding is on but the server does not support it points to `protonvpn connect --p2p` after the remote session warning and a yes. A port that expires or shows no port needs the external `natpmpc` setup script. The OpenVPN warning means the protocol is `openvpn-udp` or `openvpn-tcp` and no command or flag sets the protocol. Plan feature messages and Custom DNS messages point to the matching `config set` fix and the plan limit. Settings that vanish after sign-out reset on signout and are set again with `protonvpn config set`. An SSH session that freezes or drops during a connection change needs the warning and a yes before any change and a local console for a remote host.

##### Documentation And Tool Differences

The agent states these differences instead of inventing behavior. `protonvpn servers` prints the account.proton.me/vpn/WireGuard link while its docstring names protonvpn.com, and it does not list servers. `custom-dns --dns` help text says IPv4 or IPv6 while the validation error asks for a valid IPv4 address. The README lists WireGuard support and the CLI warns on `openvpn-udp` or `openvpn-tcp`, but the command files expose no protocol setting. The README names server counts that the Proton sources do not expose. The README places settings under `~/.config/Proton/VPN/` and logs under `~/.cache/Proton/VPN/logs/`, while the exact cache root is not in the Proton sources. The README gives version format and `versions.yml` gives `1.2.0`, but the command files expose no version flag or version command. The install page says the desktop package installs the app and the CLI while the README says the CLI cannot run alongside the GUI app, and both hold together by closing the app. The Proton sources do not document the credential store path, runtime environment variables, a fixed exit code list or an uninstall command.

##### Risk And Approval

Diagnosis is Read and runs no command. Every fix that changes state stays under its risk class. The agent shows `protonvpn disconnect`, `protonvpn connect`, `protonvpn signout` or `protonvpn config set` with its target and waits for a yes. The agent never asks for a password, a 2FA code or a security key PIN. The agent never invents the undocumented helper path, exit code, credential path or protocol flag.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Symptoms, causes, fixes and documentation and tool differences |
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact error messages and risk classes behind the fixes |
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Install and sign-in context for authentication symptoms |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Approval points for the fixes |
| `cli-proton-vpn/ROUTER.md` | Handler | `TROUBLESHOOT` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet always and never rules |
| `shared/references/safety-and-privacy.md` | Shared | Risk classes and content is data rule |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/kill-switch-other-user.md](../../manual-testing-playbook/intent-routing/kill-switch-other-user.md) | Manual playbook | Checks the kill switch error cause, the undocumented helper note and the yes gate |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

#### Related

- [Platform limits and session warning](features.md#platform-limits-and-session-warning) - platform rules and the remote session warning
- [Review and change VPN settings](#review-and-change-vpn-settings) - setting changes referenced by the fixes

## PRIVACY

### Privacy and data protection

Explains what your AI can see and do with your Proton VPN data, and how to limit that.
A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.

Explains what your AI can see and do with your Proton VPN data, and how to limit that.

#### How It Works

A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.

The page also lists what the tool itself can do and how to prevent misuse and leaks, with commands to block in an AI tool. It ends with a short note on what Proton itself sees.

#### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/PRIVACY.md` | Reference | What the tool and your AI can do, and how to prevent leaks |
| `cli-proton-vpn/ROUTER.md` | Router | Sends a privacy question to that page |

#### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/manual-testing-playbook/privacy/what-your-ai-can-see.md` | Manual playbook | VPN-012 |
| `scripts/check-routing.py` | Automated test | Replays the prompt |

#### Related

- [VPN-012](../../manual-testing-playbook/privacy/what-your-ai-can-see.md)
