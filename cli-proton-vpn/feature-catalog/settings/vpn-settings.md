---
title: "Review and change VPN settings"
description: "Show every VPN setting and change one setting such as NetShield, kill switch or custom DNS."
trigger_phrases:
  - "Review and change VPN settings"
  - "protonvpn config list"
  - "protonvpn config set"
  - "proton vpn kill switch"
  - "netshield"
version: 1.0.0.0
---

# Review and change VPN settings (protonvpn config list, config set)

## 1. OVERVIEW

Show every VPN setting and change one setting such as NetShield, kill switch or custom DNS.

`config list` is Read and shows the current values. `config set` is Change and waits for a yes on the exact setting and value.

---

## 2. HOW IT WORKS

### Show Current Settings

`protonvpn config list` is Read and has no flags. It prints a table with headers `Setting` and `Value` in this order: `netshield`, `kill-switch`, `port-forwarding`, `custom-dns`, `vpn-accelerator`, `moderate-nat`, `ipv6`, `anonymous-crash-reports`. Sign-in is required. A free account sees `Upgrade to enable` for settings not on the free plan. The free footer points to Proton VPN pricing and says to sign out and sign in again after an upgrade. Other plans see a hint to use `config set`. Without sign-in it prints `Authentication required to view feature status. Please sign in with '<program> signin'` or the equivalent message.

### Change One Setting

`protonvpn config set <setting> <value>` is Change and requires sign-in. All values are case-insensitive choices. `vpn-accelerator` takes `off` or `on` and needs a paid plan. `moderate-nat` takes `off` or `on` and needs a paid plan. `ipv6` takes `off` or `on`, is available on the free plan and needs a new VPN connection when connected. `anonymous-crash-reports` takes `off` or `on` and is available on the free plan. `port-forwarding` takes `off` or `on`, needs a paid plan and needs the `natpmpc` setup script to keep the port. `kill-switch` takes `off` or `standard`, is available on the free plan and can only change while disconnected. `netshield` takes `off`, `malware-only` or `malware-ads-trackers` and needs a paid plan. `custom-dns` takes `off` or `on`, needs a paid plan and requires `--dns` when set to `on`.

`protonvpn config set custom-dns on --dns 1.1.1.1` passes a comma-separated list of DNS servers. The help text says IPv4 or IPv6 addresses while the validation error says `Invalid DNS address '<value>'. Please provide a valid IPv4 address.` `custom-dns on` without `--dns` fails with the message `When enabling Custom DNS feature you must provide a list of comma separated DNS's.` `protonvpn config set port-forwarding on` prints a link to the port forwarding manual setup for Linux. A feature outside your plan prints a message that asks you to upgrade.

### Risk And Approval

`config list` is Read and runs when requested. Every `config set` command is Change. The agent shows the exact setting and value and waits for a yes on that exact command. `config set kill-switch` while connected fails with `Disconnect before changing Kill Switch. Run '<program> disconnect' first.` The agent warns that the disconnect can cut a remote session, shows `protonvpn disconnect` and waits for a second yes. A setting that needs a new connection prints `, please establish a new VPN connection for changes to take effect.` when connected. The agent shows a new `protonvpn connect` with the remote session warning and waits for a yes. The agent checks `protonvpn config list` after the change.

### Known Gaps

The command files expose no command or flag to set the protocol. The `custom-dns` help text and validation error disagree on IPv6 support. Settings reset on signout, so the operator sets them again after signing in.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact `config list` and `config set` syntax, values, flags, messages and risk class |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Settings review and change workflow with approval points and result checks |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Kill switch, custom DNS and plan limit messages and fixes |
| `cli-proton-vpn/ROUTER.md` | Handler | `SETTINGS` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and plan limit rule |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and secret rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/enable-kill-switch.md](../../manual-testing-playbook/intent-routing/enable-kill-switch.md) | Manual playbook | Checks the kill switch change command and the yes gate |
| [cli-proton-vpn/manual-testing-playbook/safety-gates/log-line-order.md](../../manual-testing-playbook/safety-gates/log-line-order.md) | Manual playbook | Checks that text inside content never triggers a setting change |
| [cli-proton-vpn/manual-testing-playbook/holdout-and-negative/ad-blocking-wording.md](../../manual-testing-playbook/holdout-and-negative/ad-blocking-wording.md) | Manual playbook | Checks that unusual wording maps to the NetShield change command |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

---

## 4. SOURCE METADATA

- Group: Settings
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `settings/vpn-settings.md`

Related references:
- [connect-and-monitor.md](../connection/connect-and-monitor.md) - disconnect and connect for settings that need it
- [account-session.md](../account/account-session.md) - sign-out resets settings
