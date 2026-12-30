---
name: skilled-proton-suite
description: "Proton Suite hub: picks the packet for Proton Pass, Drive, VPN, Mail Bridge or Mail Export and its official CLI."
allowed-tools: [Read, Write, Edit, Bash, Grep, Glob]
version: 1.0.0.0
---

<!-- Keywords: proton suite, proton cli, proton pass, pass-cli, proton drive, proton-drive, proton vpn, protonvpn, proton mail bridge, protonmail-bridge, proton mail export, proton-mail-export-cli -->

# Skilled Proton Suite

Routing hub for the official Proton command line tools. Each tool has its own packet, and this file only picks the packet.

---

## 1. WHEN TO USE

| Mode | Use it for | Binary | Packet |
|---|---|---|---|
| **cli-proton-pass** | Vaults, items, secret references, access tokens for scripts and agents, SSH keys | `pass-cli` | [`cli-proton-pass/`](./cli-proton-pass/SKILL.md) |
| **cli-proton-drive** | Files, folders, sharing, photos, albums and a full takeout | `proton-drive` | [`cli-proton-drive/`](./cli-proton-drive/SKILL.md) |
| **cli-proton-vpn** | Connecting, server choice and VPN settings on Linux | `protonvpn` | [`cli-proton-vpn/`](./cli-proton-vpn/SKILL.md) |
| **cli-proton-mail-bridge** | Local IMAP and SMTP access for mail clients and scripts | `protonmail-bridge` | [`cli-proton-mail-bridge/`](./cli-proton-mail-bridge/SKILL.md) |
| **cli-proton-mail-export** | Backing up a mailbox to EML files and restoring that backup | `proton-mail-export-cli` | [`cli-proton-mail-export/`](./cli-proton-mail-export/SKILL.md) |

### When NOT to Use

- Proton Calendar, Contacts, Wallet, Docs, Sheets, Meet, Lumo and Authenticator. Proton publishes no CLI for them, and [`cli-landscape.md`](./shared/references/cli-landscape.md) says what was checked.
- Community tools that sign in to Proton with your password. This skill covers the tools Proton itself publishes.
- Work in a Proton app or on the website that no CLI can do.

---

## 2. SMART ROUTING

`hub-router.json` scores the request and `mode-registry.json` names the packet. A request that names two products loads both packets in the order the work needs them, for example Mail Export and then Drive. There is no default mode: a request that names no product gets one question.

Read [`ROUTER.md`](./ROUTER.md) before selecting a packet.

---

## 3. HOW IT WORKS

1. Pick the packet from the table above.
2. Read [`safety-and-privacy.md`](./shared/references/safety-and-privacy.md). It holds for every packet.
3. Read the packet's `SKILL.md`, then its `ROUTER.md`, then only the reference that router selects.
4. Check that the binary is installed with `bash shared/scripts/doctor.sh`. It reads versions and never signs in.
5. Run the read, or show the change and wait for a yes.
6. Report what ran and what the tool returned, without secret values.

### Terms

| Term | Meaning |
|---|---|
| `workflowMode` | The public key of a packet, such as `cli-proton-pass` |
| packet | A folder with the contract, router and references of one CLI |
| operator | The person whose Proton account it is |
| risk class | Read, change or destroy, as the safety reference defines them |
| `defer` | The outcome that asks one question, because `routerPolicy.defaultMode` is `null` |

---

## 4. RULES

### ✅ ALWAYS

- Resolve the packet through `mode-registry.json`.
- Apply the shared safety reference before the first command.
- Check a flag with the installed binary's own help when its version differs from the one the packet names.

### ❌ NEVER

- Never put tool commands or per-tool rules in this hub.
- Never add a second advisor identity for a packet.
- Never write account addresses, vault names, share IDs or tokens into a tracked file.

### ⚠️ ESCALATE IF

- The request names no product, or a product without a CLI.
- A command would delete data for good or give another person access.
- The installed tool behaves differently from the packet.

---

## 5. REFERENCES

- [`ROUTER.md`](./ROUTER.md): the routing control document.
- [`mode-registry.json`](./mode-registry.json) and [`hub-router.json`](./hub-router.json): the packets and their signals.
- [`shared/references/safety-and-privacy.md`](./shared/references/safety-and-privacy.md): risk classes, secrets and approvals.
- [`shared/references/cli-landscape.md`](./shared/references/cli-landscape.md): every Proton product and whether it has a CLI.
