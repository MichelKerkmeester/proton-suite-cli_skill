---
name: cli-proton-vpn
description: "Runs the official Proton VPN CLI on Linux for connecting, server choice and VPN settings."
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob]
version: 1.0.0.0
---

<!-- Keywords: proton vpn, protonvpn, vpn cli, connect vpn, vpn kill switch, netshield, secure core server, vpn port forwarding -->

# Proton VPN CLI

Run the official Proton VPN CLI on Linux for connection work, server choice and VPN settings.

---

## 1. WHEN TO USE

### Activation Triggers

Use this skill when the operator asks to:

- Sign in to or sign out of Proton VPN.
- Connect or disconnect Proton VPN on Linux.
- Check VPN status.
- Choose a server by country, city or server ID.
- Find where servers are available.
- Change VPN settings such as kill switch or NetShield.
- Install or troubleshoot the Proton VPN CLI.

Keyword triggers: proton vpn, protonvpn, vpn cli, vpn connection, vpn kill switch, netshield, secure core server, vpn port forwarding.

### When NOT to Use

- macOS or Windows. The CLI is Linux only. Point the operator to the Proton VPN app.
- Headless setups. The README says headless setups are not supported.
- Running beside the Proton VPN GUI app. The README says the CLI cannot run alongside the GUI app.
- Proton Pass, Drive, Mail Bridge or Mail Export. Use the packet for that tool.
- A Proton product with no CLI. Read the shared landscape reference.

---

## 2. SMART ROUTING

Read [`ROUTER.md`](./ROUTER.md) before any other page of this packet. It maps the request to one intent and names the pages of that intent.

- One intent loads its own pages only. Two intents that fit equally well load both.
- When no keyword fits, choose the row in the router table that fits by meaning.
- When no row fits either, ask the questions of its fallback checklist instead of guessing.

---

## 3. HOW IT WORKS

1. Check the platform. The CLI runs on Linux only. On macOS or Windows stop and point to the Proton VPN app. The CLI cannot run beside the GUI app and headless setups are not supported.
2. Read the shared safety reference and the packet router. Confirm the risk class for the command group.
3. Check that the tool is installed with `bash shared/scripts/doctor.sh` from the hub root. It reads versions and never signs in.
4. Sign in. The operator runs `protonvpn signin alex@example.com` in an interactive terminal. The operator types the password and second factor. The agent never asks for or types them. Use `--totp` for an authenticator app or recovery code. A security key may be the default. The API may ask for browser verification. See [install-and-auth.md](./references/install-and-auth.md).
5. Show the exact command and target for Change or Access work and wait for a yes. Warn that changing the connection can cut a remote session such as SSH. This covers `connect`, `disconnect` and a `signout` that ends an active connection.
6. Run the approved command. Report what ran and what the tool returned, without secret values.
7. Check the result with a Read command such as `protonvpn status`, `protonvpn info` or `protonvpn config list`.

| Command group | Commands | Risk class |
|---|---|---|
| Sign-in | `signin` | Access |
| Sign-out | `signout` | Change |
| Account info | `info` | Read |
| Connection | `connect`, `disconnect` | Change |
| Status and server list link | `status`, `servers` | Read |
| Location discovery | `countries list`, `cities list` | Read |
| Settings read | `config list` | Read |
| Settings change | `config set <setting> <value>` | Change |

No command in this CLI deletes data for good or gives access to another person. `info` prints the account name.

---

## 4. RULES

### ✅ ALWAYS

- Read the shared safety reference before the first command.
- Check Linux before running `protonvpn`. On macOS or Windows stop and point to the Proton VPN app.
- Let the operator sign in. Never ask for or type a password, 2FA code or security key PIN.
- Show the exact command and target and wait for a yes for every Change or Access command.
- Warn that changing the connection can cut a remote session such as SSH before `connect`, `disconnect` or a connected `signout`.
- Check `protonvpn status`, `protonvpn info` or `protonvpn config list` after a change.
- Tell the operator that settings reset on signout.
- Check the installed tool's help when its version differs from 1.2.0.

### ❌ NEVER

- Never run `protonvpn` on macOS or Windows and never invent a command for them.
- Never use the CLI beside the Proton VPN GUI app or promise headless support.
- Never run `signin` for the operator or put a password, 2FA code or PIN on the command line.
- Never run `connect`, `disconnect`, `signout` or `config set` without a yes on the exact command.
- Never present a paid plan limit as a tool failure. Explain the plan limit.
- Never claim a connection is up without `status` or the command's own output.
- Never write account details or secret values into a tracked file.

### ⚠️ ESCALATE IF

- The platform is not Linux.
- The operator asks to run the CLI beside the GUI app or on a headless host.
- The request needs a password, 2FA code or security key PIN from the agent.
- The installed tool differs from version 1.2.0 or its help disagrees with this packet.
- A kill switch is owned by another user or a command asks for an administrator action.
- A connection change may cut the operator's remote session and the operator has not accepted that risk.

---

## 5. REFERENCES

- [`ROUTER.md`](./ROUTER.md): intent signals and resource map.
- [`references/command-reference.md`](./references/command-reference.md): every command and flag with its risk class.
- [`references/install-and-auth.md`](./references/install-and-auth.md): Linux install, checksum, sign-in, credentials and sign-out.
- [`references/vpn-workflows.md`](./references/vpn-workflows.md): eight end-to-end tasks with approval and result checks.
- [`references/troubleshooting.md`](./references/troubleshooting.md): symptoms, causes, fixes and documentation differences.
- [`PRIVACY.md`](./PRIVACY.md): what Proton can see, what is stored where, what the tool reports and how to turn that off.
- [`../shared/references/safety-and-privacy.md`](../shared/references/safety-and-privacy.md): shared risk classes, secrets and approvals.
- [`../shared/references/cli-landscape.md`](../shared/references/cli-landscape.md): which Proton products have a CLI.
- [`feature-catalog/`](./feature-catalog/feature-catalog.md): every feature of this tool, with its commands and risk class.
- [`manual-testing-playbook/`](./manual-testing-playbook/manual-testing-playbook.md): test prompts with the expected route and approval.

---

## 6. SUCCESS CRITERIA

- The platform is Linux or the request stopped with the app pointer.
- The operator signed in and no secret was seen or stored by the agent.
- Every Change or Access command had a yes on the exact command.
- Connection changes showed the remote session warning before the yes.
- The result was checked with the tool's own output or a Read command.
- Any unconfirmed item is reported clearly.

---

## 7. INTEGRATION POINTS

### Inputs

- The hub [`SKILL.md`](../SKILL.md) and `mode-registry.json` select this packet.
- The shared safety and privacy reference.
- Operator approval and interactive sign-in.

### Outputs

- VPN session state on the Linux host.
- Command output and a status report.
- Local logs under `~/.cache/Proton/VPN/logs/` and settings under `~/.config/Proton/VPN/` per the README.

### Related Workflows

- `cli-proton-pass` for secrets used by scripts.
- `cli-proton-drive` for file work.
- Other Proton products use their own packets through the hub.

---

## 8. QUICK REFERENCE

| Goal | Command |
|---|---|
| Sign in | `protonvpn signin alex@example.com` |
| Sign in with authenticator code | `protonvpn signin alex@example.com --totp` |
| Sign out | `protonvpn signout` |
| Show account | `protonvpn info` |
| Connect fastest server | `protonvpn connect` |
| Connect by country | `protonvpn connect --country US` |
| Connect by city | `protonvpn connect --city "New York"` |
| Connect by server ID | `protonvpn connect IT#23` |
| Connect P2P | `protonvpn connect --p2p` |
| Connect Secure Core | `protonvpn connect --securecore` |
| Connect Tor | `protonvpn connect --tor` |
| Connect random | `protonvpn connect --random` |
| Disconnect | `protonvpn disconnect` |
| Check status | `protonvpn status` |
| Server list link | `protonvpn servers` |
| List countries | `protonvpn countries list` |
| List cities | `protonvpn cities list US` |
| Show settings | `protonvpn config list` |
| Set NetShield | `protonvpn config set netshield malware-ads-trackers` |
| Set kill switch | `protonvpn config set kill-switch standard` |
| Set IPv6 | `protonvpn config set ipv6 on` |
| Set custom DNS | `protonvpn config set custom-dns on --dns 1.1.1.1` |
| Set port forwarding | `protonvpn config set port-forwarding on` |
