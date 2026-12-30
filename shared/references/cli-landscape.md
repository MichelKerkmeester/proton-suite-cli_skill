---
title: Proton CLI Landscape
description: Every Proton product, whether Proton publishes a command line tool for it and which version this skill was written against.
trigger_phrases:
  - "which proton products have a cli"
  - "proton calendar cli"
  - "official proton cli list"
importance_tier: normal
contextType: research
version: 1.0.0.0
---

# Proton CLI Landscape

Open this when a request names a Proton product that no packet covers, or when a tool may have changed.

---

## 1. OVERVIEW

### Purpose

Say which Proton products have an official CLI. The list was checked on 30 December 2026 against Proton's download pages and its GitHub organisations.

### When to Use

- A request names a product that no packet covers.
- A tool may have a newer version than the one listed here.

---

## 2. TOOLS THIS SKILL COVERS

| Product | Binary | Version checked | Runs on | Source |
|---|---|---|---|---|
| Proton Pass | `pass-cli` | 2.8.2 | macOS, Linux, Windows | [protonpass/pass-cli](https://github.com/protonpass/pass-cli) |
| Proton Drive | `proton-drive` | 0.9.0 | macOS, Linux, Windows, FreeBSD | [ProtonDriveApps/sdk](https://github.com/ProtonDriveApps/sdk/tree/main/cli) |
| Proton VPN | `protonvpn` | 1.2.0 | Linux only | [ProtonVPN/proton-vpn-cli](https://github.com/ProtonVPN/proton-vpn-cli) |
| Proton Mail Bridge | `protonmail-bridge` | 3.27.3 | macOS, Linux, Windows | [ProtonMail/proton-bridge](https://github.com/ProtonMail/proton-bridge) |
| Proton Mail Export | `proton-mail-export-cli` | source of 18 September 2026 | macOS, Linux, Windows | [ProtonMail/proton-mail-export](https://github.com/ProtonMail/proton-mail-export) |

The Pass and Drive commands come from the help of the released binaries. The VPN, Bridge and Mail Export commands come from their source code.

---

## 3. PRODUCTS WITHOUT AN OFFICIAL CLI

No official command line tool was found for Calendar, Contacts, Wallet, Docs, Sheets, Meet, Lumo, Authenticator or SimpleLogin. For mail there is no tool that reads or sends a message directly: Bridge gives a local IMAP and SMTP server, and Mail Export makes a backup.

---

## 4. LEFT OUT ON PURPOSE

- **gosop**: Proton's stateless OpenPGP command line tool. It has no link to a Proton account and serves developers who test OpenPGP.
- **Community tools**: some cover Mail, Calendar and Contacts, but they are not made or supported by Proton and take full account access.
