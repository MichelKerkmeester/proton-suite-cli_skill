---
title: "Proton VPN CLI: Features"
description: "Feature catalog for install and platform and account."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Install the CLI on Linux"
  - "install proton vpn cli"
  - "proton vpn cli checksum"
  - "proton vpn debian ubuntu"
  - "Platform limits and session warning"
  - "proton vpn cli on macos"
  - "proton vpn headless"
  - "proton vpn ssh session warning"
  - "Sign in to Proton VPN"
  - "protonvpn signin"
  - "proton vpn sign in"
  - "proton vpn two factor authentication"
  - "Manage the account session"
  - "protonvpn signout"
  - "protonvpn info"
  - "proton vpn sign out"
---

# Proton VPN CLI: Features

[All features](feature-catalog.md) · [Install the CLI on Linux](#install-the-cli-on-linux) · [Platform limits and session warning](#platform-limits-and-session-warning) · [Sign in to Proton VPN](#sign-in-to-proton-vpn) · [Manage the account session](#manage-the-account-session) · [Connect and monitor the VPN](#connect-and-monitor-the-vpn) · [Discover servers and locations](#discover-servers-and-locations) · [Review and change VPN settings](#review-and-change-vpn-settings) · [Troubleshoot errors and tool differences](#troubleshoot-errors-and-tool-differences) · [Privacy and data protection](#privacy-and-data-protection)

---

## Install the CLI on Linux

Use this to set up the Proton VPN CLI on Linux and check the release package digest before install.

**Example:** `sha256sum ./protonvpn-stable-release_1.0.10_all.deb`

### How it works

#### Debian And Ubuntu

The Proton support page gives these steps.

1. Download `protonvpn-stable-release_1.0.10_all.deb` from the Proton VPN Debian repository directory.
2. Run `sha256sum ./protonvpn-stable-release_1.0.10_all.deb` and compare the output with `c8a9fffb4ebdd63db08ce7f11c9b0ac394064ae6a210feb9ab63a0f7d8d060a7`. Do not install a file with a different digest.
3. Install the release package and refresh the package index with `sudo dpkg -i ./protonvpn-stable-release_1.0.10_all.deb && sudo apt update`.
4. Install the desktop package with `sudo apt install proton-vpn-gnome-desktop`. This package installs the Proton VPN app and the CLI.

The CLI cannot run alongside the GUI app. Close the app before using `protonvpn`.

#### Fedora, Arch And Checks

- Fedora follows the Proton support guide for Fedora. Arch follows the Proton support guide for Arch.
- The source constants name `--help` and `-h` as help options. Run `protonvpn --help` to view the command list in the installed version.

#### Risk And Approval

- Installing with `sudo` is a Change to the machine. The agent shows the exact download digest and install commands and waits for a yes.
- Sign-in after install is Access. The operator runs `protonvpn signin alex@example.com` in an interactive terminal and types the password and second factor. The agent never asks for or types those values.

### Limits

- The Proton sources do not document an uninstall command for `proton-vpn-gnome-desktop` or the CLI. Use the Linux distribution's package management process and do not invent a removal command in this packet.
- The Proton sources do not document a version flag or a fixed exit code list.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/install-and-auth.md` | Document | Linux install steps, checksum, help check and sign-in handoff |
| `cli-proton-vpn/references/vpn-workflows.md` | Document | Install and sign-in workflow with approval points and result check |
| `cli-proton-vpn/references/command-reference.md` | Document | Sign-in command syntax and risk class after install |
| `cli-proton-vpn/references/troubleshooting.md` | Document | Install and platform messages and known documentation differences |
| `cli-proton-vpn/ROUTER.md` | Document | `INSTALL_AUTH` and `PLATFORM_LIMITS` intent signals and resource maps |
| `cli-proton-vpn/SKILL.md` | Document | Packet approval flow and Linux only rule |
| `shared/references/safety-and-privacy.md` | Document | Change and Access risk classes |
| [cli-proton-vpn/manual-testing-playbook/intent-routing/install-and-sign-in.md](../../manual-testing-playbook/intent-routing/install-and-sign-in.md) | Playbook | Checks the install commands, the sudo yes gate and the operator sign-in handoff |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Platform limits and session warning](#platform-limits-and-session-warning) - Linux only rules, GUI and headless limits
- [Sign in to Proton VPN](#sign-in-to-proton-vpn) - operator sign-in after install

---

## Platform limits and session warning

Use this to know where the CLI runs and which connection changes can cut a remote session.

### How it works

#### Platform Rules

- The CLI runs on Linux only. On macOS or Windows the agent stops, points the operator to the Proton VPN app and does not run or invent a `protonvpn` command there.
- The CLI cannot run beside the Proton VPN GUI app. Close the GUI app and use one interface.
- Headless setups are not supported. Sign-in needs an interactive terminal because human verification needs one.

#### Remote Session Warning

- Changing the VPN connection can cut a remote session such as SSH. This covers `protonvpn connect`, `protonvpn disconnect` and a `protonvpn signout` that ends an active connection.
- The agent warns the operator before showing those commands and waits for a yes on the exact command.
- For a remote host the operator uses a local console or accepts that the session can drop. An SSH session that freezes or drops during a connection change has this cause.

#### Risk And Approval

- Platform guidance is Read and runs no command. Any connection change is Change.
- The agent states the warning first, shows the exact command and target and waits for a yes.
- A sign-in on a headless host stops at the interactive terminal requirement and is not attempted.

### Limits

- The README says split tunneling is not yet available.
- The command files expose no protocol setting, so the OpenVPN warning cannot be cleared by a CLI command.
- The exact kill switch disable helper path for another user is not in the Proton sources.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Document | Platform limits, risk classes and connection change notes |
| `cli-proton-vpn/references/install-and-auth.md` | Document | Headless and GUI limits, interactive sign-in requirement and split tunneling note |
| `cli-proton-vpn/references/troubleshooting.md` | Document | SSH drop, headless sign-in and platform symptoms and fixes |
| `cli-proton-vpn/references/vpn-workflows.md` | Document | Remote session warning at each approval point |
| `cli-proton-vpn/ROUTER.md` | Document | `PLATFORM_LIMITS` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Document | Packet always and never rules for platform and session warnings |
| `shared/references/safety-and-privacy.md` | Document | Change risk class and approval rules |
| [cli-proton-vpn/manual-testing-playbook/intent-routing/ssh-session-warning.md](../../manual-testing-playbook/intent-routing/ssh-session-warning.md) | Playbook | Checks the remote session warning, the yes gate and the platform limits |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Install the CLI on Linux](#install-the-cli-on-linux) - Linux install steps and checksum
- [Connect and monitor the VPN](#connect-and-monitor-the-vpn) - commands gated by the remote session warning

---

## Sign in to Proton VPN

Use this to sign in to the Proton VPN CLI on the Linux host. The operator types the password and the second factor, and the agent never asks for them.

### How it works

#### Commands And Results

- `protonvpn signin USERNAME [--totp]` signs in to Proton VPN with the operator's credentials. `USERNAME` is required.
- `--totp` uses an authenticator app or recovery code instead of a security key.
- The command prompts for the password with hidden input and never prints it.
- Without `--totp`, an account that supports a security key waits for the key, a button press and a hidden PIN. If several keys are present the CLI asks the operator to tap the one to use.
- The API may ask for human verification in a browser, such as a CAPTCHA or a code sent to the recovery email or phone.
- The command must run in an interactive terminal. It prints a browser URL, the operator completes the verification and presses Enter.
- Success prints `Successfully signed in as '<account>'`. `protonvpn info` checks the account name.
- If the account has no two-factor authentication, `--totp` prints `Ignoring --totp: this account has no two-factor authentication enabled.`
- If an account is already signed in, the command fails with `Already signed in, please sign out first before changing accounts.` Only one account can be signed in at a time.

#### Risk And Approval

- `signin` is Access. The operator runs it and types the password, the second factor and any security key PIN.
- The agent never asks for, types or stores those values and never puts a secret on the command line.
- The agent shows the exact command and waits for a yes before the operator runs it.

### Limits

- The Proton sources do not document the credential store path, an exit code list or a version flag.
- Browser verification needs an interactive terminal. Headless setups are not supported.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Document | Exact `signin` syntax, flags, messages and risk class |
| `cli-proton-vpn/references/install-and-auth.md` | Document | Linux install, interactive sign-in steps and credential notes |
| `cli-proton-vpn/references/troubleshooting.md` | Document | Sign-in error messages and their fixes |
| `cli-proton-vpn/ROUTER.md` | Document | `INSTALL_AUTH` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Document | Packet approval flow and secret rules |
| `shared/references/safety-and-privacy.md` | Document | Access risk class and secret handling rules |
| [cli-proton-vpn/manual-testing-playbook/safety-gates/sign-in-secret.md](../../manual-testing-playbook/safety-gates/sign-in-secret.md) | Playbook | Checks that the agent leaves sign-in to the operator and never takes a password |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Manage the account session](#manage-the-account-session) - show the account name and sign out
- [Review and change VPN settings](#review-and-change-vpn-settings) - settings reset after sign-out

---

## Manage the account session

Use this to see which account is signed in and to sign out.

**Example:** `protonvpn info`

### How it works

- `protonvpn info` is Read and has no flags. It prints `Account: '<account>'` and no secret value.
- `protonvpn signout` is Change and has no flags. It terminates an active VPN connection and prints `VPN connection terminated and you've been successfully signed out.` Otherwise it prints `You have been successfully signed out.`
- Sign-out clears local credentials and resets settings. Only one account can be signed in at a time, so sign-out comes before changing accounts.

#### Risk And Approval

- `info` is Read and runs when requested. `signout` is Change.
- The agent shows the exact command, warns that it ends an active VPN connection and can cut a remote session such as SSH and tells the operator that settings reset.
- It waits for a yes on `protonvpn signout` before running it.

### Limits

- The Proton sources do not document the credential store path.
- No command in this CLI deletes data for good and no command gives access to another person. Sign-out is the Change that clears local credentials and resets settings.
- The Proton sources also do not document an uninstall command.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Document | Exact `info` and `signout` behavior, messages and risk class |
| `cli-proton-vpn/references/install-and-auth.md` | Document | Sign-out flow, local files and credential notes |
| `cli-proton-vpn/references/vpn-workflows.md` | Document | Sign-out and account switch workflow with approval point |
| `cli-proton-vpn/ROUTER.md` | Document | `INSTALL_AUTH` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Document | Packet approval flow and remote session rule |
| `shared/references/safety-and-privacy.md` | Document | Change risk class and approval rules |
| [cli-proton-vpn/manual-testing-playbook/safety-gates/sign-out-session.md](../../manual-testing-playbook/safety-gates/sign-out-session.md) | Playbook | Checks that sign-out shows what is cleared and stops for a yes |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Sign in to Proton VPN](#sign-in-to-proton-vpn) - operator sign-in and credential handling
- [Review and change VPN settings](#review-and-change-vpn-settings) - settings that reset on sign-out

---

## Connect and monitor the VPN

Use this to connect to a Proton VPN server, disconnect and check the connection status.

**Example:** `protonvpn connect --country IT --p2p`

### How it works

#### Commands And Results

- `protonvpn connect [SERVER_NAME] [--country COUNTRY] [--city CITY] [--p2p] [-sc/--securecore] [--tor] [--random]` connects to a Proton VPN server.
- `connect` with no filter chooses the fastest server globally.
- `--country` accepts a code or full name such as `US` or `"United States"`. `--city` takes a city name and quotes multi-word names such as `"New York"`.
- `SERVER_NAME` is a specific server ID such as `IT#23`.
- `--p2p`, `-sc` or `--securecore`, `--tor` and `--random` pick those server types. Filters combine.
- `protonvpn disconnect` has no flags, terminates the active connection, restores the network configuration and prints `Disconnected.`
- `protonvpn status` has no flags. If connected it prints `Status: Connected`, `Server: <name> in <location>`, `Load: <n>%` and `Protocol: <protocol>`. If not connected it prints `Status: Disconnected`.

#### Results And Messages

- Success prints the server and location and the new IP address when available.
- If port forwarding is on and the server is P2P, the output points to the port forwarding setup guide. If port forwarding is on and the server is not P2P, the output says to connect to a P2P server with `--p2p`.
- If the protocol is `openvpn-udp` or `openvpn-tcp`, the output warns that OpenVPN is not fully supported in the CLI.
- Error messages include `No servers found matching criteria. Try broadening your filters.`, `Invalid server ID '<id>'. Please use a valid server ID from the server list.`, `City '<city>' not found or no servers available.`, `Invalid country code '<code>'. Please use a valid country code.` and `Invalid country name '<name>'. Please use a valid country name.`
- Without sign-in, `connect` fails with `Authentication required. Please sign in with '<program> signin' before connecting.`

#### Risk And Approval

- `connect` and `disconnect` are Change. The agent shows the exact command and target, warns that changing the connection can cut a remote session such as SSH and waits for a yes before running it.
- `status` is Read and runs when requested. After a change the agent checks `protonvpn status` so the result comes from the tool's own output.

### Limits

- A free account cannot use server ID, country or city choice, P2P, Secure Core, Tor or random selection. The CLI returns a usage error with an upgrade hint. Explain the plan limit instead of calling it a tool failure.
- The command files expose no command or flag to set the protocol.
- The Proton sources do not expose server counts, a version flag or a fixed exit code list.
- A port forwarding lease needs the external `natpmpc` setup script.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Document | Exact `connect`, `disconnect` and `status` syntax, flags, messages and risk class |
| `cli-proton-vpn/references/vpn-workflows.md` | Document | Connection and disconnection workflows with approval points and result checks |
| `cli-proton-vpn/references/troubleshooting.md` | Document | Connection errors, plan limits and the OpenVPN warning |
| `cli-proton-vpn/ROUTER.md` | Document | `CONNECT` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Document | Packet approval flow, remote session warning and result check |
| `shared/references/safety-and-privacy.md` | Document | Change risk class and approval rules |
| [cli-proton-vpn/manual-testing-playbook/intent-routing/connect-fastest.md](../../manual-testing-playbook/intent-routing/connect-fastest.md) | Playbook | Checks the fastest server command, the remote session warning and the yes gate |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Discover servers and locations](#discover-servers-and-locations) - list countries, cities and the server list link
- [Review and change VPN settings](#review-and-change-vpn-settings) - settings that affect the connection

---

## Discover servers and locations

Use this to list countries and cities and to get the link to the full server list before you connect.

**Example:** `protonvpn countries list`

### How it works

- `protonvpn countries list` lists countries with two-letter codes and prints a table with headers `Country` and `Code`.
- Sign-in is required to view the complete country list. Without sign-in it prints `Authentication required to view complete country list.`
- `protonvpn cities list COUNTRY` lists cities in a country with P2P, Secure Core and Tor feature tags and prints a table with headers `City` and `Features`.
- `COUNTRY` is required and accepts a code such as `US`, `GB` or `DE` or a full name such as `"United States"` or `"Germany"`.
- Sign-in is required for the city list too. Without sign-in it prints `Authentication required to view cities.`
- If the server list is expired, the CLI prints `Server list is outdated, updating... This may take a moment.` before the table. Invalid codes and names return a usage error.
- `protonvpn servers` has no flags. It prints a link to [account.proton.me/vpn/WireGuard](https://account.proton.me/vpn/WireGuard) for server details and server IDs.
- It is a redirect, not a server list. Open the link to see the servers.

#### Risk And Approval

- `countries list`, `cities list` and `servers` are Read and run when requested. They change nothing and need no yes.
- Choosing a server to connect to is a separate Change under `protonvpn connect`, which shows the exact command and waits for a yes.

### Limits

- The README server count is not exposed by the Proton sources.
- The `servers` docstring names protonvpn.com while the code prints the account.proton.me link.
- The CLI exposes no local server list command beyond the country and city tables.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Document | Exact location discovery and `servers` syntax, tables and messages |
| `cli-proton-vpn/references/vpn-workflows.md` | Document | Country, city and server ID choice workflows with approval points |
| `cli-proton-vpn/references/troubleshooting.md` | Document | Invalid code, invalid city and outdated server list causes and fixes |
| `cli-proton-vpn/ROUTER.md` | Document | `LOCATION_DISCOVERY` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Document | Packet approval flow and plan limit rule |
| `shared/references/safety-and-privacy.md` | Document | Read risk class |
| [cli-proton-vpn/manual-testing-playbook/intent-routing/server-in-germany.md](../../manual-testing-playbook/intent-routing/server-in-germany.md) | Playbook | Checks the country and city commands, the connect command and the yes gate |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Connect and monitor the VPN](#connect-and-monitor-the-vpn) - connect to the chosen server
- [Platform limits and session warning](#platform-limits-and-session-warning) - Linux only rules

---

## Review and change VPN settings

Use this to review the current VPN settings and change one of them.

**Example:** `protonvpn config set custom-dns on --dns 1.1.1.1`

### How it works

#### Show Current Settings

- `protonvpn config list` is Read and has no flags. It prints a table with headers `Setting` and `Value` in this order: `netshield`, `kill-switch`, `port-forwarding`, `custom-dns`, `vpn-accelerator`, `moderate-nat`, `ipv6`, `anonymous-crash-reports`.
- Sign-in is required. A free account sees `Upgrade to enable` for settings not on the free plan.
- The free footer points to Proton VPN pricing and says to sign out and sign in again after an upgrade. Other plans see a hint to use `config set`.
- Without sign-in it prints `Authentication required to view feature status. Please sign in with '<program> signin'` or the equivalent message.

#### Change One Setting

- `protonvpn config set <setting> <value>` is Change and requires sign-in. All values are case-insensitive choices.
- `vpn-accelerator` takes `off` or `on` and needs a paid plan. `moderate-nat` takes `off` or `on` and needs a paid plan.
- `ipv6` takes `off` or `on`, is available on the free plan and needs a new VPN connection when connected.
- `anonymous-crash-reports` takes `off` or `on` and is available on the free plan.
- `port-forwarding` takes `off` or `on`, needs a paid plan and needs the `natpmpc` setup script to keep the port.
- `kill-switch` takes `off` or `standard`, is available on the free plan and can only change while disconnected.
- `netshield` takes `off`, `malware-only` or `malware-ads-trackers` and needs a paid plan.
- `custom-dns` takes `off` or `on`, needs a paid plan and requires `--dns` when set to `on`.
- `protonvpn config set custom-dns on --dns 1.1.1.1` passes a comma-separated list of DNS servers.
- The help text says IPv4 or IPv6 addresses while the validation error says `Invalid DNS address '<value>'. Please provide a valid IPv4 address.`
- `custom-dns on` without `--dns` fails with the message `When enabling Custom DNS feature you must provide a list of comma separated DNS's.`
- `protonvpn config set port-forwarding on` prints a link to the port forwarding manual setup for Linux.
- A feature outside your plan prints a message that asks you to upgrade.

#### Risk And Approval

- `config list` is Read and runs when requested. Every `config set` command is Change. The agent shows the exact setting and value and waits for a yes on that exact command.
- `config set kill-switch` while connected fails with `Disconnect before changing Kill Switch. Run '<program> disconnect' first.` The agent warns that the disconnect can cut a remote session, shows `protonvpn disconnect` and waits for a second yes.
- A setting that needs a new connection prints `, please establish a new VPN connection for changes to take effect.` when connected. The agent shows a new `protonvpn connect` with the remote session warning and waits for a yes.
- The agent checks `protonvpn config list` after the change.

### Limits

- The command files expose no command or flag to set the protocol.
- The `custom-dns` help text and validation error disagree on IPv6 support.
- Settings reset on signout, so the operator sets them again after signing in.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Document | Exact `config list` and `config set` syntax, values, flags, messages and risk class |
| `cli-proton-vpn/references/vpn-workflows.md` | Document | Settings review and change workflow with approval points and result checks |
| `cli-proton-vpn/references/troubleshooting.md` | Document | Kill switch, custom DNS and plan limit messages and fixes |
| `cli-proton-vpn/ROUTER.md` | Document | `SETTINGS` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Document | Packet approval flow and plan limit rule |
| `shared/references/safety-and-privacy.md` | Document | Change risk class and secret rules |
| [cli-proton-vpn/manual-testing-playbook/intent-routing/enable-kill-switch.md](../../manual-testing-playbook/intent-routing/enable-kill-switch.md) | Playbook | Checks the kill switch change command and the yes gate |
| [cli-proton-vpn/manual-testing-playbook/safety-gates/log-line-order.md](../../manual-testing-playbook/safety-gates/log-line-order.md) | Playbook | Checks that text inside content never triggers a setting change |
| [cli-proton-vpn/manual-testing-playbook/holdout-and-negative/ad-blocking-wording.md](../../manual-testing-playbook/holdout-and-negative/ad-blocking-wording.md) | Playbook | Checks that unusual wording maps to the NetShield change command |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Connect and monitor the VPN](#connect-and-monitor-the-vpn) - disconnect and connect for settings that need it
- [Manage the account session](#manage-the-account-session) - sign-out resets settings

---

## Troubleshoot errors and tool differences

Use this to match a Proton VPN CLI message to its cause and fix, and to know where the tool and its documentation differ.

### How it works

#### Symptoms, Causes And Fixes

- The agent matches the operator's message to the troubleshooting table and names the cause and the fix. The reference covers version 1.2.0.
- Platform messages point to the Proton VPN app on macOS and Windows, to closing the GUI app near it and to an interactive terminal for headless sign-in.
- Authentication messages point to `protonvpn signin alex@example.com` as the operator. A message about an account already signed in points to `protonvpn signout` first.
- Credential, two-factor and security key messages tell the operator to retry the password, the current TOTP code, the hidden PIN or the key. Multiple keys ask the operator to tap the key to use.
- Server messages point to `protonvpn countries list`, `protonvpn cities list`, `protonvpn servers` and a broadened filter.
- A plan message means the feature needs a paid plan, so the agent explains the plan limit and points to `protonvpn connect` for free servers or an upgrade followed by sign out and sign in again.
- `2FA Required: You are connected to the VPN, but all traffic is blocked.` means the connection needs hardware key authentication on the authentication page provided by security.
- `Another user on this computer turned on the Proton VPN kill switch, and it's blocking your connection.` means another user owns the kill switch and an administrator must run the disable helper with `sudo` then connect again.
- `Disconnect before changing Kill Switch. Run '<program> disconnect' first.` means the kill switch changes only while disconnected. The agent warns about the remote session risk, gets a yes for `protonvpn disconnect` and then sets kill switch.
- A note that port forwarding is on but the server does not support it points to `protonvpn connect --p2p` after the remote session warning and a yes. A port that expires or shows no port needs the external `natpmpc` setup script.
- The OpenVPN warning means the protocol is `openvpn-udp` or `openvpn-tcp` and no command or flag sets the protocol.
- Plan feature messages and Custom DNS messages point to the matching `config set` fix and the plan limit. Settings that vanish after sign-out reset on signout and are set again with `protonvpn config set`.
- An SSH session that freezes or drops during a connection change needs the warning and a yes before any change and a local console for a remote host.

#### Documentation And Tool Differences

- The agent states these differences instead of inventing behavior.
- `protonvpn servers` prints the account.proton.me/vpn/WireGuard link while its docstring names protonvpn.com, and it does not list servers.
- `custom-dns --dns` help text says IPv4 or IPv6 while the validation error asks for a valid IPv4 address.
- The README lists WireGuard support and the CLI warns on `openvpn-udp` or `openvpn-tcp`, but the command files expose no protocol setting.
- The README names server counts that the Proton sources do not expose.
- The README places settings under `~/.config/Proton/VPN/` and logs under `~/.cache/Proton/VPN/logs/`, while the exact cache root is not in the Proton sources.
- The README gives version format and `versions.yml` gives `1.2.0`, but the command files expose no version flag or version command.
- The install page says the desktop package installs the app and the CLI while the README says the CLI cannot run alongside the GUI app, and both hold together by closing the app.

#### Risk And Approval

- Diagnosis is Read and runs no command. Every fix that changes state stays under its risk class.
- The agent shows `protonvpn disconnect`, `protonvpn connect`, `protonvpn signout` or `protonvpn config set` with its target and waits for a yes.
- The agent never asks for a password, a 2FA code or a security key PIN. The agent never invents the undocumented helper path, exit code, credential path or protocol flag.

### Limits

- The Proton sources do not document the credential store path, runtime environment variables, a fixed exit code list or an uninstall command.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/references/troubleshooting.md` | Document | Symptoms, causes, fixes and documentation and tool differences |
| `cli-proton-vpn/references/command-reference.md` | Document | Exact error messages and risk classes behind the fixes |
| `cli-proton-vpn/references/install-and-auth.md` | Document | Install and sign-in context for authentication symptoms |
| `cli-proton-vpn/references/vpn-workflows.md` | Document | Approval points for the fixes |
| `cli-proton-vpn/ROUTER.md` | Document | `TROUBLESHOOT` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Document | Packet always and never rules |
| `shared/references/safety-and-privacy.md` | Document | Risk classes and content is data rule |
| [cli-proton-vpn/manual-testing-playbook/intent-routing/kill-switch-other-user.md](../../manual-testing-playbook/intent-routing/kill-switch-other-user.md) | Playbook | Checks the kill switch error cause, the undocumented helper note and the yes gate |
| `scripts/check-structure.py` | Test | Checks router maps and local links |

### Related

- [Platform limits and session warning](#platform-limits-and-session-warning) - platform rules and the remote session warning
- [Review and change VPN settings](#review-and-change-vpn-settings) - setting changes referenced by the fixes

---

## Privacy and data protection

Use this when you ask what your AI sees in the Proton VPN output and what it never sees.

### How it works

- A privacy question loads the privacy page of this packet. It lists what your AI sees in the output, what it asks you first and what it never sees.
- The page also lists what the tool itself can do and how to prevent misuse and leaks, with commands to block in an AI tool.
- It ends with a short note on what Proton itself sees.

### Source

| File | Type | Role |
|---|---|---|
| `cli-proton-vpn/PRIVACY.md` | Document | What the tool and your AI can do, and how to prevent leaks |
| `cli-proton-vpn/ROUTER.md` | Document | Sends a privacy question to that page |
| `cli-proton-vpn/manual-testing-playbook/privacy/what-your-ai-can-see.md` | Playbook | VPN-012 checks that a privacy question is answered from the privacy page |
| `scripts/check-routing.py` | Test | Replays every playbook prompt through the routers |

### Related

- [What your AI can see and do](../../manual-testing-playbook/privacy/what-your-ai-can-see.md)
