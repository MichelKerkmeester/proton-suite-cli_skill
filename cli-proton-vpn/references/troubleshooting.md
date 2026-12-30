---
title: "Proton VPN CLI Troubleshooting"
description: "Symptoms, causes and fixes for the Proton VPN CLI and every place where the documentation and the version 1.2.0 tool differ."
trigger_phrases:
  - "proton vpn cli troubleshooting"
  - "proton vpn not connecting"
  - "proton vpn error fix"
  - "proton vpn kill switch error"
  - "proton vpn documentation differences"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton VPN CLI Troubleshooting

Open this when a `protonvpn` command fails or when the tool does not match its documentation. Each entry names the symptom, the cause and the fix from the version 1.2.0 source.

---

## 1. OVERVIEW

### Purpose

Collect the error messages, failure causes and documentation differences for the Proton VPN CLI version 1.2.0.

### When to Use

Open after a failed command, a confusing message or a mismatch between the README and the tool. The CLI runs on Linux only. On macOS or Windows stop and point to the Proton VPN app. The CLI cannot run beside the GUI app and headless setups are not supported.

---

## 2. DOCUMENTATION AND TOOL DIFFERENCES

These are the places where the README, docstrings and help text differ from the tool.

- `protonvpn servers`: the function docstring says it prints the link to the full server list on protonvpn.com. The code prints a link to [account.proton.me/vpn/WireGuard](https://account.proton.me/vpn/WireGuard). It does not list servers and has no flags.
- `protonvpn config set custom-dns --dns`: the option help says comma-separated IPv4 or IPv6 addresses. The validation error says `Please provide a valid IPv4 address.`
- Protocol support: the README lists WireGuard support and the CLI warns when the protocol is `openvpn-udp` or `openvpn-tcp`. The command files expose no command or flag to set the protocol.
- Server counts: the README says 19,000+ servers in 139 countries. The Proton sources do not expose those counts. The `servers` command only prints a link.
- Local paths: the README says settings live under `~/.config/Proton/VPN/` and logs under `~/.cache/Proton/VPN/logs/`. The source builds the log directory from `VPNExecutionEnvironment().path_cache` plus `logs` and names the log file prefix `vpn-cli`. The exact cache root is not in the Proton sources.
- Version: the README says version format `[major][minor][patch]` and `versions.yml` gives `1.2.0`. The command files expose no version flag or version command.
- Install page and README: the support page says `proton-vpn-gnome-desktop` installs the app and the CLI. The README says the CLI cannot run alongside the GUI app. Both hold together. Close the app before using the CLI.
- Undocumented items: the Proton sources do not document the credential store path, runtime environment variables, a fixed exit code list or an uninstall command. Do not invent them.

---

## 3. SYMPTOMS, CAUSES AND FIXES

| Symptom | Cause | Fix |
|---|---|---|
| `protonvpn` is missing or the operator asks for it on macOS or Windows | The CLI is Linux only and no commands exist for macOS or Windows | Use the Proton VPN app on macOS or Windows. Install on Linux only. |
| The CLI fails near the GUI app | The README says the CLI cannot run alongside the Proton VPN GUI app | Close the GUI app and use one interface. |
| Sign-in fails in a script or a headless host | Human verification needs an interactive terminal and headless setups are not supported | Run the sign-in command in an interactive terminal on a Linux desktop session. |
| Sign-in fails at browser verification with a message about an interactive terminal | `sys.stdin.isatty()` is false | Run `protonvpn signin alex@example.com` in an interactive terminal. |
| `Human verification failed. Please try again.` | The API rejected the completed verification | Run `signin` again to get a new verification and complete it. |
| `Authentication required. Please sign in with '<program> signin' before connecting.` | The operator is not signed in | Run `protonvpn signin alex@example.com` as the operator. |
| `Authentication required to view complete country list.` | The operator is not signed in | Run `protonvpn signin alex@example.com`. |
| `Authentication required to view cities.` | The operator is not signed in | Run `protonvpn signin alex@example.com`. |
| `Authentication required to set feature status.` or the `view feature status` variant | The operator is not signed in | Run `protonvpn signin alex@example.com`. |
| `Already signed in, please sign out first before changing accounts.` | One account can be signed in at a time | Run `protonvpn signout`, then sign in with the other account. |
| `Authentication failed. Please check your username and password and try again.` | The API rejected the credentials | The operator checks the username and password and retries. The agent never asks for or types them. |
| `Invalid two-factor authentication code. Please try again.` | The TOTP or recovery code was rejected | The operator retries with a current code. Use `--totp` for an authenticator app or recovery code. |
| `Incorrect PIN. Please try again.` | The security key PIN was wrong | The operator retries the hidden PIN prompt. |
| `Security key authentication failed. Please try again.` | The security key step failed | Retry the key or use `protonvpn signin alex@example.com --totp`. |
| `No security key detected. Insert your security key and press Enter` | No key was seen or the key was unplugged | Insert the key and press Enter. |
| `Multiple security keys were found. Tap the one you want to use.` | More than one key is present | Tap the key to use. |
| `Server list is outdated, updating... This may take a moment.` | The local server list expired | Wait for the update and rerun the command. |
| `No servers found matching criteria. Try broadening your filters.` | The filters match no server | Relax or remove filters and try again. |
| `Invalid server ID '<id>'. Please use a valid server ID from the server list.` | The server ID is wrong | Run `protonvpn servers` and open the printed link to find a valid ID. |
| `City '<city>' not found or no servers available.` | The city is unknown or has no matching server | Run `protonvpn cities list US` or the country code to see available cities. |
| `Invalid country code '<code>'. Please use a valid country code.` | The country code is wrong | Run `protonvpn countries list` and use a two-letter code. |
| `Invalid country name '<name>'. Please use a valid country name.` | The full country name is wrong | Run `protonvpn countries list` and use a listed name. |
| A message that server ID, location, P2P, Secure Core, Tor or random selection is not on the free plan | The feature needs a paid plan | Use `protonvpn connect` for free servers or upgrade. After an upgrade, sign out and sign in again. |
| `2FA Required: You are connected to the VPN, but all traffic is blocked.` | The connection needs hardware key authentication | Go to the authentication page provided by security and authenticate with the hardware key. Traffic is enabled after that. |
| `Another user on this computer turned on the Proton VPN kill switch, and it's blocking your connection.` | Another user owns the kill switch | An administrator must run the disable helper with `sudo`. The exact helper path comes from the VPN package and is not in the Proton sources. Then connect again. |
| `Disconnect before changing Kill Switch. Run '<program> disconnect' first.` | Kill switch can only change while disconnected | Warn about the remote session risk, get a yes for `protonvpn disconnect`, then set kill switch. |
| `Note: Port forwarding is enabled but this server does not support it.` | Port forwarding is on and the server is not P2P | Run `protonvpn connect --p2p` after the remote session warning and a yes. |
| Port forwarding is enabled but the port expires or no port is shown | The port lease needs the external `natpmpc` setup script | Follow the [port forwarding manual setup for Linux](https://protonvpn.com/support/port-forwarding-manual-setup#linux). |
| `OpenVPN is not fully supported in CLI and you may experience instability.` | The configured protocol is `openvpn-udp` or `openvpn-tcp` | The command files expose no protocol setting. The warning itself recommends WireGuard. |
| `<feature> feature is not available on your current subscription plan.` | The setting needs a paid plan | Upgrade, then sign out and sign in again. `protonvpn config list` shows `Upgrade to enable` for unavailable settings. |
| `When enabling Custom DNS feature you must provide a list of comma separated DNS's.` | `custom-dns on` was given without `--dns` | Add a comma-separated list such as `--dns 1.1.1.1,8.8.8.8`. |
| `Invalid DNS address '<value>'. Please provide a valid IPv4 address.` | The DNS value failed validation | Use a valid IP address. The help text says IPv4 or IPv6 while the error text says IPv4. See the differences section. |
| Settings change or vanish after sign-out | Settings reset on signout | Sign in again and set the settings with `protonvpn config set`. |
| An SSH session freezes or drops during connect, disconnect or signout | Changing the VPN connection changes the network path | Warn and get a yes before any connection change. For a remote host, use a local console or accept the risk. |

---

## 4. RELATED RESOURCES

- [`../SKILL.md`](../SKILL.md): packet rules and approval flow.
- [`command-reference.md`](./command-reference.md): every command and flag with its risk class.
- [`install-and-auth.md`](./install-and-auth.md): Linux install, checksum, sign-in and sign-out.
- [`vpn-workflows.md`](./vpn-workflows.md): end-to-end tasks with approval points and checks.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
