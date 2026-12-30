---
title: "Platform limits and session warning"
description: "State the Linux only rules, the GUI and headless limits and the remote session warning."
trigger_phrases:
  - "Platform limits and session warning"
  - "proton vpn cli on macos"
  - "proton vpn headless"
  - "proton vpn ssh session warning"
version: 1.0.0.0
---

# Platform limits and session warning (protonvpn platform rules)

## 1. OVERVIEW

State the Linux only rules, the GUI and headless limits and the remote session warning.

The packet stops platform requests that cannot work and warns before any connection change that can cut a remote session.

---

## 2. HOW IT WORKS

### Platform Rules

The CLI runs on Linux only. On macOS or Windows the agent stops, points the operator to the Proton VPN app and does not run or invent a `protonvpn` command there. The CLI cannot run beside the Proton VPN GUI app, so close the GUI app and use one interface. Headless setups are not supported. Sign-in needs an interactive terminal because human verification needs one. The README also says split tunneling is not yet available.

### Remote Session Warning

Changing the VPN connection can cut a remote session such as SSH. This covers `protonvpn connect`, `protonvpn disconnect` and a `protonvpn signout` that ends an active connection. The agent warns the operator before showing those commands and waits for a yes on the exact command. For a remote host the operator uses a local console or accepts that the session can drop. An SSH session that freezes or drops during a connection change has this cause.

### Risk And Approval

Platform guidance is Read and runs no command. Any connection change is Change. The agent states the warning first, shows the exact command and target and waits for a yes. A sign-in on a headless host stops at the interactive terminal requirement and is not attempted.

### Known Gaps

The README says split tunneling is not yet available. The command files expose no protocol setting, so the OpenVPN warning cannot be cleared by a CLI command. The exact kill switch disable helper path for another user is not in the Proton sources.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Platform limits, risk classes and connection change notes |
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Headless and GUI limits, interactive sign-in requirement and split tunneling note |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | SSH drop, headless sign-in and platform symptoms and fixes |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Remote session warning at each approval point |
| `cli-proton-vpn/ROUTER.md` | Handler | `PLATFORM_LIMITS` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet always and never rules for platform and session warnings |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/ssh-session-warning.md](../../manual-testing-playbook/intent-routing/ssh-session-warning.md) | Manual playbook | Checks the remote session warning, the yes gate and the platform limits |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

---

## 4. SOURCE METADATA

- Group: Install And Platform
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `install-and-platform/platform-limits.md`

Related references:
- [install-on-linux.md](install-on-linux.md) - Linux install steps and checksum
- [connect-and-monitor.md](../connection/connect-and-monitor.md) - commands gated by the remote session warning
