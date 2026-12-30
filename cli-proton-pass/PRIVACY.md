---
title: "Proton Pass: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton Pass data, what the tool and the AI can do with it and how to prevent misuse and leaks."
trigger_phrases:
  - "proton pass ai privacy"
  - "what can the ai see in proton pass"
  - "proton pass data protection"
importance_tier: important
contextType: general
version: 1.0.0.0
---

# Proton Pass: What Your AI Can See and Do

**Your AI can see the names in your vaults. It sees a password only when a command prints one, and this skill asks you first.**

---

## 1. OVERVIEW

- A normal list shows titles and folder names, but no passwords, usernames or notes.
- A script can use a password without your AI seeing it.
- With your own sign-in, your AI can technically reach everything your account can.
- With an agent token, it reaches only the vaults you pick. That is the safest way.

What your AI sees goes to the company behind it. Depending on your plan and settings, that company can keep it or use it for training. Many AI tools also save the chat on your computer.

---

## 2. WHAT THE TOOL CAN DO

- **Look up**: vaults, items, folders, who has access and account details.
- **Show secrets**: passwords, notes, cards and one-time codes.
- **Use secrets**: hand them to a script or fill them into a file.
- **Change**: create, edit, move, trash and restore items and vaults.
- **Share**: invite people, make tokens and hand over a vault.
- **Copy out**: export your vaults to a file, readable or encrypted.
- **Destroy**: delete items, folders and vaults for good.
- **SSH**: load your SSH keys, so a program can sign in with them.

**At worst:** With your full sign-in, someone who misuses your AI could copy every password or delete a vault. An agent token for one vault keeps that small.

---

## 3. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| Vault names, item titles, item types, folder names and dates | Yes, in a normal list |
| Usernames, passwords, notes and card numbers | Only after your yes, when a command prints the item |
| One-time codes | Only after your yes |
| A password used by a script | No, `run` hides it in the output, unless the script changes or stores it |
| A file filled with real secrets | Not from the command, but your AI can open the file later |
| Your Proton password | No, you type it yourself |

---

## 4. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| List vaults and items | Does it when you ask |
| Create, change, move or trash an item | Asks first |
| Show or use a secret | Asks first |
| Share a vault or make a token | Asks first and says who gets what |
| Delete an item or vault for good | Asks first and says what is lost |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

---

## 5. HOW TO PREVENT MISUSE AND LEAKS

### Before You Start

- Make an agent token with `pass-cli agent create`. Give it one vault and an end date.
- Give the token the viewer role, so it cannot change anything. It can still read every password in that vault.
- Make a separate vault for your AI and put only what it needs in there. Leave out your bank, your email and your recovery codes.
- Set the token up yourself. Its value is shown once and does not belong in the chat.
- Working with your own sign-in? Run `pass-cli session create-lock`. The tool then locks after five quiet minutes, and only your code opens it. An agent token cannot have this lock.

### While Your AI Works

- Ask your AI to use a password through `run`, and not to show it.
- Say no to a command with `--show-secrets` or `--no-masking`, or to an export without `--encrypt`.
- Say no to a script you do not know. It gets the real password.

### When You Are Done

- Check `pass-cli agent monitor`. It shows what the token opened and the reason it gave.
- Delete files that were filled with real secrets.
- Delete the token, or run `pass-cli logout`.

### Block Commands in Your AI Tool

This example is for Claude Code. Add it to `.claude/settings.json`. `deny` blocks a command and `ask` always asks you first. Other AI tools have settings like this too.

```json
{
  "permissions": {
    "deny": [
      "Bash(pass-cli item view *)",
      "Bash(pass-cli item totp *)",
      "Bash(pass-cli item list *--show-secrets*)",
      "Bash(pass-cli export *)",
      "Bash(pass-cli item delete *)",
      "Bash(pass-cli folder delete *)",
      "Bash(pass-cli vault delete *)"
    ],
    "ask": [
      "Bash(pass-cli *)"
    ]
  }
}
```

These rules stop the usual form of a command. A script can still go around them, so keep the other steps too.

### When Something Went Wrong

1. Delete the token with `pass-cli agent delete`. It stops working at once.
2. Change every password that was in the chat or in that vault.

---

## 6. WHAT PROTON SEES

Proton cannot read your items. It does know your email aliases, because it forwards that mail. Set `PROTON_PASS_DISABLE_TELEMETRY` to turn off its anonymous usage statistics.

---

## 7. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Pass CLI agent documentation](https://github.com/protonpass/pass-cli/blob/main/docs/public/docs/commands/agent.md)
- [Pass CLI source](https://github.com/protonpass/pass-cli)
- [Proton Pass privacy policy](https://proton.me/pass/privacy-policy)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
