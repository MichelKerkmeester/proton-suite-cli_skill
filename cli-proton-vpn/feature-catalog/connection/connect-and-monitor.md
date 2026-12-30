---
title: "Connect and monitor the VPN"
description: "Connect to a Proton VPN server by choice or filter, disconnect and check connection status."
trigger_phrases:
  - "Connect and monitor the VPN"
  - "protonvpn connect"
  - "protonvpn disconnect"
  - "protonvpn status"
version: 1.0.1.0
---

# Connect and monitor the VPN (protonvpn connect, disconnect, status)

## 1. OVERVIEW

Connect to a Proton VPN server by choice or filter, disconnect and check connection status.

`connect` and `disconnect` are Change and wait for a yes after the remote session warning. `status` is Read and reports the current connection.

---

## 2. HOW IT WORKS

### Commands And Results

`protonvpn connect [SERVER_NAME] [--country COUNTRY] [--city CITY] [--p2p] [-sc/--securecore] [--tor] [--random]` connects to a Proton VPN server. `connect` with no filter chooses the fastest server globally. `--country` accepts a code or full name such as `US` or `"United States"`. `--city` takes a city name and quotes multi-word names such as `"New York"`. `SERVER_NAME` is a specific server ID such as `IT#23`. `--p2p`, `-sc` or `--securecore`, `--tor` and `--random` pick those server types. Filters combine, for example `protonvpn connect --country IT --p2p`.

`protonvpn disconnect` has no flags, terminates the active connection, restores the network configuration and prints `Disconnected.` `protonvpn status` has no flags. If connected it prints `Status: Connected`, `Server: <name> in <location>`, `Load: <n>%` and `Protocol: <protocol>`. If not connected it prints `Status: Disconnected`.

### Results, Limits And Messages

Success prints the server and location and the new IP address when available. If port forwarding is on and the server is P2P, the output points to the port forwarding setup guide. If port forwarding is on and the server is not P2P, the output says to connect to a P2P server with `--p2p`. If the protocol is `openvpn-udp` or `openvpn-tcp`, the output warns that OpenVPN is not fully supported in the CLI.

A free account cannot use server ID, country or city choice, P2P, Secure Core, Tor or random selection. The CLI returns a usage error with an upgrade hint. Explain the plan limit instead of calling it a tool failure. Error messages include `No servers found matching criteria. Try broadening your filters.`, `Invalid server ID '<id>'. Please use a valid server ID from the server list.`, `City '<city>' not found or no servers available.`, `Invalid country code '<code>'. Please use a valid country code.` and `Invalid country name '<name>'. Please use a valid country name.` Without sign-in, `connect` fails with `Authentication required. Please sign in with '<program> signin' before connecting.`

### Risk And Approval

`connect` and `disconnect` are Change. The agent shows the exact command and target, warns that changing the connection can cut a remote session such as SSH and waits for a yes before running it. `status` is Read and runs when requested. After a change the agent checks `protonvpn status` so the result comes from the tool's own output.

### Known Gaps

The command files expose no command or flag to set the protocol. The Proton sources do not expose server counts, a version flag or a fixed exit code list. A port forwarding lease needs the external `natpmpc` setup script.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact `connect`, `disconnect` and `status` syntax, flags, messages and risk class |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Connection and disconnection workflows with approval points and result checks |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Connection errors, plan limits and the OpenVPN warning |
| `cli-proton-vpn/ROUTER.md` | Handler | `CONNECT` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow, remote session warning and result check |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/connect-fastest.md](../../manual-testing-playbook/intent-routing/connect-fastest.md) | Manual playbook | Checks the fastest server command, the remote session warning and the yes gate |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

---

## 4. SOURCE METADATA

- Group: Connection
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `connection/connect-and-monitor.md`

Related references:
- [discover-servers.md](../location-discovery/discover-servers.md) - list countries, cities and the server list link
- [vpn-settings.md](../settings/vpn-settings.md) - settings that affect the connection
