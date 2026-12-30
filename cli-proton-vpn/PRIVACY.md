---
title: "Proton VPN: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton VPN data, what the tool and the AI can do with it and how to prevent misuse and leaks."
trigger_phrases:
  - "proton vpn ai privacy"
  - "what can the ai see in proton vpn"
  - "proton vpn data protection"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton VPN: What Your AI Can See and Do

**Your AI can see whether you are connected and to which server. This tool shows it nothing about the websites you visit.**

---

## 1. OVERVIEW

- Your AI sees your account name, the server, its location and your VPN settings.
- The tool has no command that shows your browsing.
- Your AI asks before it connects, disconnects or changes a setting.
- The VPN does not hide your chat. The company behind your AI still knows your account there.

What your AI sees goes to the company behind it. Depending on your plan and settings, that company can keep it or use it for training. Many AI tools also save the chat on your computer.

---

## 2. WHAT THE TOOL CAN DO

- **Look up**: your status, account name, countries, cities and settings.
- **Connect**: to the fastest server, a country, a city or one server.
- **Disconnect**: end the connection.
- **Change**: the kill switch, ad blocking, DNS and other settings.
- **Sign out**: this also resets your settings.

**At worst:** Someone who misuses your AI could disconnect you or turn off your protection, so your real address shows. They could also set another DNS server, which then sees the names of the sites you visit.

---

## 3. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| Connected or not, server, location and protocol | Yes, when it checks the status |
| Your Proton account name | Yes, when it asks which account is signed in |
| Your VPN settings | Yes |
| The websites you visit | No, the tool does not show them |
| Log files of the tool | Only when it opens them to solve a problem |
| Your Proton password | No, you type it yourself |

---

## 4. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| Check the status or list countries | Does it when you ask |
| Connect, disconnect or change a setting | Asks first and warns when a remote session can drop |
| Sign out | Asks first, because it also resets your settings |
| Delete data for good | Cannot, the tool has no command for that |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

---

## 5. HOW TO PREVENT MISUSE AND LEAKS

### Before You Start

- Turn on the kill switch yourself. The internet then stops when the VPN drops.

### While Your AI Works

- Read a command that starts with `protonvpn config set` before you say yes.
- Say no to a DNS server that you do not know.
- Leave out your account name when you paste an error in the chat.
- Read a log yourself before your AI opens it.

### When You Are Done

- Check the connection yourself when it matters, with `protonvpn status`.
- Run `protonvpn signout` when nobody should use the VPN from this computer.

### Block Commands in Your AI Tool

This example is for Claude Code. Add it to `.claude/settings.json`. `deny` blocks a command and `ask` always asks you first. Other AI tools have settings like this too.

```json
{
  "permissions": {
    "deny": [
      "Bash(protonvpn config set kill-switch off *)",
      "Bash(protonvpn config set custom-dns on *)"
    ],
    "ask": [
      "Bash(protonvpn *)"
    ]
  }
}
```

These rules stop the usual form of a command. A script can still go around them, so keep the other steps too.

### When Something Went Wrong

1. Stop what you were doing online, then connect again.
2. Check your settings with `protonvpn config list` and set them back.

---

## 6. WHAT PROTON SEES

Proton says it keeps no logs of what you do online. Run `protonvpn config set anonymous-crash-reports off` to stop the crash reports.

---

## 7. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [VPN CLI source](https://github.com/ProtonVPN/proton-vpn-cli)
- [No-logs policy](https://protonvpn.com/support/no-logs-vpn)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
