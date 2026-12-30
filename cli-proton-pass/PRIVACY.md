---
title: "Proton Pass: What Your AI Can See and Do"
description: "What an AI agent can see of your Proton Pass data, what it can do with it and how to limit that."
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

## 2. WHAT YOUR AI CAN SEE

| Your data | Does your AI see it? |
|---|---|
| Vault names, item titles, item types, folder names and dates | Yes, in a normal list |
| Usernames, passwords, notes and card numbers | Only after your yes, when a command prints the item |
| One-time codes | Only after your yes |
| A password used by a script | No, `run` hides it in the output, unless the script changes or stores it |
| A file filled with real secrets | Not from the command, but your AI can open the file later |
| Your Proton password | No, you type it yourself |

---

## 3. WHAT YOUR AI CAN DO

| Action | What your AI does |
|---|---|
| List vaults and items | Does it when you ask |
| Create, change, move or trash an item | Asks first |
| Show or use a secret | Asks first |
| Share a vault or make a token | Asks first and says who gets what |
| Delete an item or vault for good | Asks first and says what is lost |

"Asks first" is a rule of this skill, not a lock. An AI can make a mistake. Turn on the approval prompts of your AI tool, so that it also has to ask there.

---

## 4. HOW TO LIMIT IT

- Make an agent token with `pass-cli agent create`. Give it one vault and an end date.
- Give the token the viewer role, so it cannot change anything. It can still read every password in that vault.
- Put only what your AI needs in that vault.
- Check `pass-cli agent monitor` now and then. It shows what the token opened and the reason it gave.
- Set the token up yourself. Its value is shown once and does not belong in the chat.
- Delete the token when the job is done. It stops working at once.

---

## 5. WHAT PROTON SEES

Proton cannot read your items. It does know your email aliases, because it forwards that mail. Set `PROTON_PASS_DISABLE_TELEMETRY` to turn off its anonymous usage statistics.

---

## 6. SOURCES

Checked on 30 December 2026 in Proton's source code and documentation, not with a real account.

- [Pass CLI agent documentation](https://github.com/protonpass/pass-cli/blob/main/docs/public/docs/commands/agent.md)
- [Pass CLI source](https://github.com/protonpass/pass-cli)
- [Proton Pass privacy policy](https://proton.me/pass/privacy-policy)
- [What Your AI Can See and Do](../PRIVACY.md), for what counts for every tool
