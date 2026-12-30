---
title: "Proton VPN CLI Command Reference"
description: "Every command and flag of the Proton VPN CLI version 1.2.0 with exact syntax, grouped behavior and risk class."
trigger_phrases:
  - "protonvpn command reference"
  - "protonvpn connect flags"
  - "protonvpn config set settings"
  - "proton vpn cli commands"
  - "protonvpn risk class"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton VPN CLI Command Reference

Open this when you need the exact syntax, flag or risk class of a `protonvpn` command. It covers every command found in the version 1.2.0 source files.

---

## 1. OVERVIEW

### Purpose

The reference lists every command and flag found in the Proton VPN CLI version 1.2.0 source code.

### When to Use

Open before running or approving a `protonvpn` command. Risk classes follow [safety-and-privacy.md](../../shared/references/safety-and-privacy.md). The program name comes from the base name of the invoked file with `protonvpn` as fallback. The source constants name `--help` and `-h` as help options. Exit codes and a version flag are not documented in the Proton sources.

Limits: the CLI runs on Linux only. No commands exist on macOS or Windows, point the operator to the Proton VPN app. The CLI cannot run beside the Proton VPN GUI app. Headless setups are not supported. No command in this CLI deletes data for good or gives access to another person. `info` prints the signed-in account name. `signin` prompts for the password and second factor with hidden input and never prints them.

---

## 2. ACCOUNT COMMANDS

| Command | What it does | Risk |
|---|---|---|
| `protonvpn signin USERNAME [--totp]` | Sign in to Proton VPN with your credentials. | Access |
| `protonvpn signout` | Sign out, clear local credentials and end an active connection. Settings reset on signout. | Change |
| `protonvpn info` | Display the signed-in account name. | Read |

### `signin` flags and behavior

| Argument or flag | Required | Meaning |
|---|---|---|
| `USERNAME` | Yes | Proton account username. |
| `--totp` | No | Use an authenticator app or recovery code instead of a security key. |

The command prompts for the password with hidden input. If the account has no two-factor authentication, `--totp` prints `Ignoring --totp: this account has no two-factor authentication enabled.` The API may ask for human verification in a browser, such as a CAPTCHA or a code sent to the recovery email or phone. The command must run in an interactive terminal. Press Enter after the verification is complete. Without `--totp`, an account that supports a security key waits for the key, a button press and a hidden PIN. If the operator is already signed in, the command fails with `Already signed in, please sign out first before changing accounts.` Success prints `Successfully signed in as '<account>'`.

### `signout`

No flags. It terminates an active VPN connection and prints `VPN connection terminated and you've been successfully signed out.` Otherwise it prints `You have been successfully signed out.` It clears local credentials and settings reset on signout. This Change can cut a remote session such as SSH.

### `info`

No flags. It prints `Account: '<account>'`. No secret value is printed.

---

## 3. CONNECTION COMMANDS

| Command | What it does | Risk |
|---|---|---|
| `protonvpn connect [SERVER_NAME] [--country COUNTRY] [--city CITY] [--p2p] [-sc/--securecore] [--tor] [--random]` | Connect to a Proton VPN server. | Change |
| `protonvpn disconnect` | Terminate the active VPN connection and restore the network configuration. | Change |
| `protonvpn status` | Show connection status, server and location, load percentage and protocol. | Read |
| `protonvpn servers` | Print a link to view server details and server IDs. It does not list servers. | Read |

### `connect` flags

| Argument or flag | Required | Meaning |
|---|---|---|
| `SERVER_NAME` | No | Specific server by ID, for example `IT#23`. |
| `--country COUNTRY` | No | Fastest server in a country. Accepts a code or full name, for example `US` or `"United States"`. |
| `--city CITY` | No | Fastest server in a city. Use quotes for multi-word names, for example `"New York"`. |
| `--p2p` | No | Fastest P2P-optimized server. |
| `-sc`, `--securecore` | No | Fastest Secure Core server. |
| `--tor` | No | Fastest Tor server. |
| `--random` | No | Random available server. |

Notes:

- `connect` with no filter chooses the fastest server globally.
- Filters combine, for example `protonvpn connect --country IT --p2p`.
- A free account cannot use server ID, country or city choice, P2P, Secure Core, Tor or random selection. The CLI returns a usage error with an upgrade hint.
- Changing the connection can cut a remote session such as SSH. Warn the operator and wait for a yes before running.
- Success prints the server and location and the new IP address when available. If port forwarding is on and the server is P2P, the output points to the port forwarding setup guide. If port forwarding is on and the server is not P2P, the output says to connect to a P2P server with `--p2p`. If the protocol is `openvpn-udp` or `openvpn-tcp`, the output warns that OpenVPN is not fully supported in the CLI.

### `disconnect`

No flags. It prints `Disconnected.` Warn before running because it can cut a remote session such as SSH.

### `status`

No flags. If connected it prints `Status: Connected`, `Server: <name> in <location>`, `Load: <n>%` and `Protocol: <protocol>`. If not connected it prints `Status: Disconnected`.

### `servers`

No flags. It prints a link to [account.proton.me/vpn/WireGuard](https://account.proton.me/vpn/WireGuard) for detailed server information and server IDs. It is a redirect, not a server list.

---

## 4. LOCATION DISCOVERY COMMANDS

| Command | What it does | Risk |
|---|---|---|
| `protonvpn countries list` | List countries with two-letter codes. Sign-in is required to view the complete list. | Read |
| `protonvpn cities list COUNTRY` | List cities in a country with P2P, Secure Core and Tor feature tags. Sign-in is required. | Read |

`countries` and `cities` are command groups with no flags. `countries list` has no flags. `cities list` has one required argument.

| Argument or flag | Required | Meaning |
|---|---|---|
| `COUNTRY` | Yes | Country code such as `US`, `GB` or `DE` or a full name such as `"United States"` or `"Germany"`. |

`countries list` prints a table with headers `Country` and `Code`. `cities list` prints a table with headers `City` and `Features`. If the server list is expired, the CLI prints `Server list is outdated, updating... This may take a moment.` before the table. Invalid codes and names return a usage error.

---

## 5. SETTINGS COMMANDS

`protonvpn config` is a command group with two subcommands, `list` and `set`. The groups have no flags.

| Command | What it does | Risk |
|---|---|---|
| `protonvpn config list` | Show the current value of every setting. Sign-in is required. | Read |
| `protonvpn config set <setting> <value>` | Change one setting. Sign-in is required. | Change |

### `config list`

No flags. It prints a table with headers `Setting` and `Value` in this order: `netshield`, `kill-switch`, `port-forwarding`, `custom-dns`, `vpn-accelerator`, `moderate-nat`, `ipv6`, `anonymous-crash-reports`. A free account sees `Upgrade to enable` for settings not on the free plan. The free footer points to [Proton VPN pricing](https://account.protonvpn.com/pricing) and says to sign out and sign in again after an upgrade. Other plans see a hint to use `config set`.

### `config set` settings

All values are case-insensitive choices.

| Setting | Values | Notes | Risk |
|---|---|---|---|
| `vpn-accelerator` | `off`, `on` | VPN Accelerator. Paid plan required. | Change |
| `moderate-nat` | `off`, `on` | Moderate NAT for gaming and P2P. Paid plan required. | Change |
| `ipv6` | `off`, `on` | IPv6 support. Available on the free plan. Requires a new VPN connection when connected. | Change |
| `anonymous-crash-reports` | `off`, `on` | Anonymous crash reports. Available on the free plan. | Change |
| `port-forwarding` | `off`, `on` | Port forwarding for P2P. Paid plan required. Requires the natpmpc setup script to keep the port. | Change |
| `kill-switch` | `off`, `standard` | Block internet if VPN drops. Available on the free plan. Can only be changed while disconnected. | Change |
| `netshield` | `off`, `malware-only`, `malware-ads-trackers` | Ad and malware blocking. Paid plan required. | Change |
| `custom-dns` | `off`, `on` | Custom DNS servers. Paid plan required. Requires `--dns` when set to `on`. Requires a new VPN connection when connected. | Change |

### `custom-dns` flag

| Argument or flag | Required | Meaning |
|---|---|---|
| `STATE` | Yes | `off` or `on`. |
| `--dns DNS_CSV` | Yes when `STATE` is `on` | Comma-separated DNS server IPs. The help text says IPv4 or IPv6. The validation error says valid IPv4 address. |

Notes:

- Every `config set` command is Change and needs a yes on the exact command.
- `config set kill-switch` while connected fails with `Disconnect before changing Kill Switch. Run '<program> disconnect' first.` That disconnect can cut a remote session. Warn and wait for a yes.
- A setting that needs a new VPN connection prints `, please establish a new VPN connection for changes to take effect.` when connected. A new connection can cut a remote session.
- `custom-dns on` without `--dns` fails with a usage error. An invalid address fails with `Invalid DNS address '<value>'. Please provide a valid IPv4 address.`
- `port-forwarding on` prints a link to the [port forwarding manual setup for Linux](https://protonvpn.com/support/port-forwarding-manual-setup#linux).
- A feature outside the plan prints `<feature> feature is not available on your current subscription plan. Please upgrade to access this feature.`
- Without sign-in the CLI prints `Authentication required to set feature status. Please sign in with '<program> signin'` or the `view feature status` variant for `config list`.

---

## 6. RISK CLASS SUMMARY

| Risk class | Commands |
|---|---|
| Read | `info`, `status`, `servers`, `countries list`, `cities list`, `config list` |
| Change | `signout`, `connect`, `disconnect`, `config set <setting> <value>` |
| Access | `signin` |
| Destroy | None. No command in this CLI deletes data for good. |

No command in this CLI gives access to another person or prints a secret. `signin` handles operator secrets with hidden input.

---

## 7. RELATED RESOURCES

- [`../SKILL.md`](../SKILL.md): packet rules and approval flow.
- [`vpn-workflows.md`](./vpn-workflows.md): end-to-end tasks with approval points and checks.
- [`install-and-auth.md`](./install-and-auth.md): Linux install, checksum, sign-in and sign-out.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes, fixes and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
