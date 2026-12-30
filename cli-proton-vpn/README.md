---
title: "Proton VPN for AI Agents"
description: "A VPN connection in one sentence, on Linux and without leaving the terminal."
trigger_phrases:
  - "proton vpn cli"
  - "protonvpn"
  - "proton vpn on linux"
  - "connect proton vpn"
  - "proton vpn kill switch"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton VPN

**A VPN connection in one sentence, on Linux and without leaving the terminal.**

---

## 1. 📝 OVERVIEW

Name a country, ask for the fastest server or turn on the kill switch. Your agent knows the official Proton VPN CLI, checks the connection afterwards and tells you where you ended up.

It also looks out for you: a new connection can cut an SSH session, so it warns you before it runs one.

**What's inside**

- **Quick Connect** - the fastest server, or a random one
- **Pick a Place** - a country, a city or one exact server
- **Special Routes** - Secure Core, Tor and servers for P2P
- **Kill Switch** - block the internet when the VPN drops
- **NetShield** - block malware, and ads and trackers too when you want
- **More Settings** - custom DNS, port forwarding, VPN Accelerator, moderate NAT and IPv6
- **Clear Status** - see whether you are connected, to which server and how busy it is

The [feature catalog](feature-catalog/feature-catalog.md) lists every feature with its commands.

---

## 2. 🚀 QUICK START

1. Use a Linux desktop with Debian, Ubuntu, Fedora or Arch.
2. Follow the [install guide](references/install-and-auth.md). It includes the checksum step for Debian and Ubuntu.
3. Sign in yourself:

   ```bash
   protonvpn signin alex@example.com
   ```

4. Ask your agent for something small, such as "Is Proton VPN connected right now?"

---

## 3. 💬 WHAT YOU CAN ASK

Plain sentences are enough. Name Proton VPN, and say what you want:

```text
Connect Proton VPN to the fastest server in Germany.
```

```text
Which cities in Japan does Proton VPN have?
```

```text
Turn on the Proton VPN kill switch.
```

```text
Proton VPN says the country code is invalid. What is wrong?
```

---

## 4. 🔒 YOUR YES COMES FIRST

| Kind of command | Example | What your agent does |
|---|---|---|
| Read | Check the status or list countries | Runs it |
| Change | Connect, disconnect, sign out or change a setting | Shows the command, warns about open remote sessions and waits |
| Access | Sign in | Leaves the password and the second factor to you |

You sign in yourself. Your agent never asks for a password or a code. The [safety rules](../shared/references/safety-and-privacy.md) have the details.

---

## 5. ❓ FAQ

### Does it work on macOS or Windows?

No. Proton publishes this CLI for Linux only. Use the Proton VPN app there.

### Can I use a free account?

Yes, to connect and disconnect. Choosing a server, country or city needs a paid plan, and so do most settings. The kill switch and IPv6 also work on the free plan.

### Can it run on a server without a desktop?

No. Proton does not support that, and the CLI cannot run beside the Proton VPN app either.

### Does Proton keep a record of what I visit?

Proton says it does not, and outside experts checked that. [Privacy](PRIVACY.md) shows what the tool itself keeps and reports.

---

## 6. 📚 RELATED DOCUMENTS

**Using Proton VPN**

- **[→ Install and Sign-In](references/install-and-auth.md)** - setup, step by step
- **[→ Workflows](references/vpn-workflows.md)** - eight tasks from start to finish
- **[→ Privacy](PRIVACY.md)** - what Proton can see and what stays on your computer
- **[→ Troubleshooting](references/troubleshooting.md)** - errors and what fixes them
- **[→ Command Reference](references/command-reference.md)** - every command and flag

**How this packet works**

- **[→ Skill](SKILL.md)** - the rules your agent follows
- **[→ Router](ROUTER.md)** - how a request finds the right page
- **[→ Test Playbook](manual-testing-playbook/manual-testing-playbook.md)** - prompts to try, no account needed
- **[→ Proton Suite](../README.md)** - all five tools
