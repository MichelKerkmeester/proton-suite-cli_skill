---
title: "Discover servers and locations"
description: "List countries and cities for server choice and print the link to the full server list."
trigger_phrases:
  - "Discover servers and locations"
  - "protonvpn countries list"
  - "protonvpn cities list"
  - "protonvpn servers"
version: 1.0.0.0
---

# Discover servers and locations (protonvpn countries list, cities list, servers)

## 1. OVERVIEW

List countries and cities for server choice and print the link to the full server list.

All three commands are Read. They help the operator pick a country, a city or a server ID before a separate Change connects to it.

---

## 2. HOW IT WORKS

### Commands And Results

`protonvpn countries list` lists countries with two-letter codes and prints a table with headers `Country` and `Code`. Sign-in is required to view the complete list. Without sign-in it prints `Authentication required to view complete country list.`

`protonvpn cities list COUNTRY` lists cities in a country with P2P, Secure Core and Tor feature tags and prints a table with headers `City` and `Features`. `COUNTRY` is required and accepts a code such as `US`, `GB` or `DE` or a full name such as `"United States"` or `"Germany"`. Sign-in is required. Without sign-in it prints `Authentication required to view cities.` If the server list is expired, the CLI prints `Server list is outdated, updating... This may take a moment.` before the table. Invalid codes and names return a usage error.

`protonvpn servers` has no flags. It prints a link to [account.proton.me/vpn/WireGuard](https://account.proton.me/vpn/WireGuard) for server details and server IDs. It is a redirect, not a server list. Open the link to see the servers.

### Risk And Approval

`countries list`, `cities list` and `servers` are Read and run when requested. They change nothing and need no yes. Choosing a server to connect to is a separate Change under `protonvpn connect`, which shows the exact command and waits for a yes.

### Known Gaps

The README server count is not exposed by the Proton sources. The `servers` docstring names protonvpn.com while the code prints the account.proton.me link. The CLI exposes no local server list command beyond the country and city tables.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact location discovery and `servers` syntax, tables and messages |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Country, city and server ID choice workflows with approval points |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Invalid code, invalid city and outdated server list causes and fixes |
| `cli-proton-vpn/ROUTER.md` | Handler | `LOCATION_DISCOVERY` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and plan limit rule |
| `shared/references/safety-and-privacy.md` | Shared | Read risk class |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/server-in-germany.md](../../manual-testing-playbook/intent-routing/server-in-germany.md) | Manual playbook | Checks the country and city commands, the connect command and the yes gate |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

---

## 4. SOURCE METADATA

- Group: Location Discovery
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `location-discovery/discover-servers.md`

Related references:
- [connect-and-monitor.md](../connection/connect-and-monitor.md) - connect to the chosen server
- [platform-limits.md](../install-and-platform/platform-limits.md) - Linux only rules
