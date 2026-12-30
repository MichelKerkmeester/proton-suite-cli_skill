---
title: "Proton VPN: Privacy and Data Protection"
description: "What Proton can see when you use Proton VPN, what stays on your computer, what the tool reports and how to stay safe."
trigger_phrases:
  - "proton vpn privacy"
  - "proton vpn data protection"
  - "proton vpn telemetry"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton VPN: Privacy and Data Protection

**Proton keeps no record of what you do online. A VPN hides your address from websites, but it does not make you anonymous on a site where you sign in.**

---

## 1. OVERVIEW

- Proton says it logs no traffic, no connection times and no IP addresses, and outside experts checked that.
- Proton does know your account and your plan.
- Crash reports are on until you turn them off.
- The kill switch is off until you turn it on.
- Your internet provider sees that you use a VPN, not what you do with it.

---

## 2. WHAT PROTON CAN SEE

| Data | Can Proton read it? |
|---|---|
| Websites you visit and your traffic | Not logged, according to the no-logs policy |
| Your IP address and connection times | Not logged, according to the no-logs policy |
| DNS requests | Handled inside the tunnel on Proton servers, unless you set custom DNS |
| Your account and plan | Yes |

---

## 3. WHAT IS ON YOUR COMPUTER

| What | Where | Encrypted? |
|---|---|---|
| Sign-in details | Password store of your Linux desktop | Protected by your system |
| Sign-in details when no password store works | A file in the Proton settings folder | No, the source falls back to plain text |
| Settings | `~/.config/Proton/VPN/` | No |
| Logs | `~/.cache/Proton/VPN/logs/` | No |

---

## 4. WHAT THE TOOL REPORTS TO PROTON

Crash reports go to a Proton address. The source removes email addresses and your user name in folder paths, and it identifies your computer by a hash. The shared VPN library also counts connections, on by default: whether it worked, the protocol, your type of plan and how long connecting took. It holds no server or address.

**Turn it off**

- Run `protonvpn config set anonymous-crash-reports off`.
- The connection statistics have no command in this version of the CLI.

---

## 5. HOW TO STAY SAFE

- Turn on the kill switch with `protonvpn config set kill-switch standard`. Without it, your real address shows when the VPN drops.
- Custom DNS sends your lookups to the server you choose, so that provider can see them.
- A site where you sign in still knows who you are.
- Look through a log before you send it to someone.
- What your agent reads also goes to the company behind that AI. Ask for the minimum, and see [Privacy across the Proton Suite](../PRIVACY.md).

---

## 6. CLEAN UP

`protonvpn signout` clears the sign-in details and resets your settings, so the crash report choice and the kill switch go back to their defaults. Delete the log folder yourself.

---

## 7. SOURCES

Checked on 30 December 2026. Proton's policies say what Proton promises. The source code shows what the tool does.

- [Proton VPN privacy policy](https://protonvpn.com/privacy-policy)
- [No-logs policy](https://protonvpn.com/support/no-logs-vpn)
- [VPN CLI source](https://github.com/ProtonVPN/proton-vpn-cli)
- [VPN library source](https://github.com/ProtonVPN/python-proton-vpn-api-core)
