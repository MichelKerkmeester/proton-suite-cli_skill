<div align="center">

# Proton Suite - Skill for AI agents

[![GitHub Stars](https://img.shields.io/github/stars/MichelKerkmeester/skilled_skill_proton-suite?style=for-the-badge&logo=github&color=fce566&labelColor=222222)](https://github.com/MichelKerkmeester/skilled_skill_proton-suite/stargazers)
[![License](https://img.shields.io/github/license/MichelKerkmeester/skilled_skill_proton-suite?style=for-the-badge&color=7bd88f&labelColor=222222)](LICENSE)
[![Last Commit](https://img.shields.io/github/last-commit/MichelKerkmeester/skilled_skill_proton-suite?style=for-the-badge&color=5ad4e6&labelColor=222222)](https://github.com/MichelKerkmeester/skilled_skill_proton-suite/commits/main)

<a href="https://www.buymeacoffee.com/michelkerkmeester"><img src="https://raw.githubusercontent.com/MichelKerkmeester/skilled-agent-harness_spec-driven-loops/main/.github/buy-me-a-coffee.png" alt="Buy me a coffee" width="184" /></a>

**[Quick start](#3--quick-start)** · **[The five modes](#4--the-five-modes)** · **[Safety](#5--safety)** · **[FAQ](#8--faq)**

</div>

&nbsp;

## 1. 📝 OVERVIEW

Run Proton from your terminal by asking for what you want. This skill teaches an AI agent the official Proton command line tools: their real commands, how you sign in and what needs your yes first.

```text
put the API key from my Work vault into this script without showing it
upload this folder to Proton Drive and skip what is already there
back up my Proton mailbox before I clean it up
```

Works with any agent that reads `AGENTS.md`, such as Claude Code, Codex, OpenCode, Pi and Mistral Vibe.

**What's inside**

- **Five modes** - one for each official Proton CLI, and only the one you need is loaded
- **Commands checked at the source** - taken from the released program or its source code, because the online documentation is behind in places
- **Secrets stay hidden** - your agent can use a password in a script without reading it
- **Your yes comes first** - for every change, share, token and delete
- **Private by default** - a check blocks addresses, tokens and home paths before a commit

> This is an independent project. It is not made or supported by Proton AG.

&nbsp;

## 2. 🗺️ HOW IT WORKS

```text
   your request
        │
        ▼
   SKILL.md            picks the mode by product
        │
        ▼
   shared safety       read, change, access or destroy
        │
        ▼
   one packet          commands, sign-in, workflows
        │
        ▼
   your yes            when anything would change
        │
        ▼
   result              checked with the tool's own output
```

&nbsp;

## 3. 🚀 QUICK START

1. Clone this repository and open the folder in your agent.
2. Turn on the privacy check:

   ```bash
   bash scripts/install-hooks.sh
   ```

3. See which Proton tools you have:

   ```bash
   bash shared/scripts/doctor.sh
   ```

4. Install the ones you want with the guide in the table below, then sign in yourself. Your agent never needs your password.
5. Ask for something small, such as `list my Proton Pass vaults`.

&nbsp;

## 4. 🧭 THE FIVE MODES

| Mode | What you can do | Runs on | Install |
| --- | --- | --- | --- |
| [Proton Pass](cli-proton-pass/README.md) | Find items, use secrets in scripts, give an agent limited access, load SSH keys | macOS, Linux, Windows | [Guide](cli-proton-pass/references/install-and-auth.md) |
| [Proton Drive](cli-proton-drive/README.md) | Upload, download, share, manage photos, export everything | macOS, Linux, Windows, FreeBSD | [Guide](cli-proton-drive/references/install-and-auth.md) |
| [Proton VPN](cli-proton-vpn/README.md) | Connect, pick a server, change VPN settings | Linux | [Guide](cli-proton-vpn/references/install-and-auth.md) |
| [Proton Mail Bridge](cli-proton-mail-bridge/README.md) | Use Proton Mail in a mail client or script through IMAP and SMTP | macOS, Linux, Windows | [Guide](cli-proton-mail-bridge/references/install-and-auth.md) |
| [Proton Mail Export](cli-proton-mail-export/README.md) | Back up a mailbox and restore that backup | macOS, Linux, Windows | [Guide](cli-proton-mail-export/references/install-and-auth.md) |

Proton publishes no CLI for Calendar, Contacts, Wallet, Docs, Sheets, Meet, Lumo or Authenticator. The [landscape page](shared/references/cli-landscape.md) lists what was checked.

&nbsp;

## 5. 🔒 SAFETY

| Kind of command | Example | What your agent does |
| --- | --- | --- |
| Read | List a folder | Runs it |
| Change | Upload a file | Shows the command and waits |
| Access | Share a vault or make a public link | Shows who gets what and waits |
| Destroy | Empty the trash | Shows what is lost and waits |

The full rules are in [Safety and Privacy](shared/references/safety-and-privacy.md).

&nbsp;

## 6. 📁 YOUR OWN SETUP

`specs/` holds two tracks. `specs/system/` is the public history of this skill. [`specs/personal/`](specs/personal/README.md) is yours: plans and notes about your own Proton account stay on your machine.

Files your agent makes for you go to `export/`, which is private too.

&nbsp;

## 7. ✅ CHECKS

```bash
python3 -I scripts/privacy-check.py --tree
python3 -I scripts/check-structure.py
```

The first finds personal data in tracked files. The second checks that every mode, route and link agrees. GitHub runs both on every push.

&nbsp;

## 8. ❓ FAQ

**Does this give an AI access to my passwords?**
Not by itself. With Proton Pass you can create an agent token that reaches only the vaults you name, expires and keeps a log.

**Do I need a paid plan?**
For Mail Bridge yes. Proton Pass lists its CLI for paid plans. Mail Export is available to everyone. Each install guide names what Proton states.

**Can I use Proton VPN from the terminal on a Mac?**
No. Proton publishes that CLI for Linux only, so the skill points you to the app.

&nbsp;

## 9. 📄 LICENSE

[MIT](LICENSE). Proton, Proton Mail, Proton Drive, Proton Pass and Proton VPN are trademarks of Proton AG.
