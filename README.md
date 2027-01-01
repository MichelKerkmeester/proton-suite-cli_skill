<div align="center">

# Proton Suite - Skill for AI Agents

[![GitHub Stars](https://img.shields.io/github/stars/MichelKerkmeester/proton-suite-cli_skill?style=for-the-badge&logo=github&color=fce566&labelColor=222222)](https://github.com/MichelKerkmeester/proton-suite-cli_skill/stargazers)
[![License](https://img.shields.io/github/license/MichelKerkmeester/proton-suite-cli_skill?style=for-the-badge&color=7bd88f&labelColor=222222)](LICENSE)
[![Last Commit](https://img.shields.io/github/last-commit/MichelKerkmeester/proton-suite-cli_skill?style=for-the-badge&color=5ad4e6&labelColor=222222)](https://github.com/MichelKerkmeester/proton-suite-cli_skill/commits/main)

<a href="https://www.buymeacoffee.com/michelkerkmeester"><img src="https://raw.githubusercontent.com/MichelKerkmeester/skilled-agent-harness_spec-driven-loops/main/.github/buy-me-a-coffee.png" alt="Buy me a coffee" width="184" /></a>

**[Quick start](#3--quick-start)** · **[Modes](#4--modes)** · **[Safety](#5--safety-and-approval)** · **[FAQ](#11--faq)**

</div>

&nbsp;

## 1. 📝 OVERVIEW

Your Proton account from the terminal, in plain words: say what you want and an AI agent runs the right official Proton tool.

There are no commands to learn. The skill picks the tool, knows its real commands and shows you anything that would change your account before it runs. You sign in yourself, so the agent never needs your password.

It never guesses a command. Every command comes from the released program or its source code, because Proton's online documentation is behind in places.

Built for Proton users who work with an agent CLI that reads `AGENTS.md`, such as Claude Code, Codex, OpenCode, Pi or Mistral Vibe.

**What's inside**

- **Proton Pass** - find items, use a password in a script without showing it, load SSH keys and give an agent limited access
- **Proton Drive** - upload, download, share, manage photos and take everything out
- **Proton VPN** - connect, pick a country and change VPN settings on Linux
- **Proton Mail Bridge** - use Proton Mail in a mail client or a script
- **Proton Mail Export** - back up a mailbox and put that backup back
- **Smart Routing** - only the tool you need is loaded, and two tools run in the right order
- **Your Yes First** - every change, share, sign-in and delete waits for you
- **Hidden Secrets** - passwords and tokens stay out of replies, logs and files
- **Privacy Explained** - what your AI can see and do with your data, per tool
- **Feature Catalogs** - one for the hub and one per tool, with everything it can do
- **Test Playbooks** - one for the hub and one per tool, with prompts you can try yourself
- **Privacy Check** - blocks addresses, tokens and home folder paths before a commit

> This is an independent project. It is not made or supported by Proton AG.

&nbsp;

## 2. 🗺️ HOW IT WORKS

### THE FOUNDATION

Three building blocks carry a request through the Proton Suite:

1. **Routing** reads which Proton product you mean and opens that packet. It asks one question when you name none

2. **Safety** sorts the command: read, change, access or destroy. Only a read runs without your yes

3. **Checks** compare the result with the output of the tool itself before the reply calls it done

From request to result:

```text
                      YOUR REQUEST
                           │
                           ▼
        ┌─────────────────────────────────────┐
        │  ROUTING                            │
        │  1. One product     one packet      │
        │  2. Two products    in work order   │
        │  3. No product      one question    │
        └──┬───────┬───────┬───────┬───────┬──┘
           │       │       │       │       │
           ▼       ▼       ▼       ▼       ▼
         PASS    DRIVE    VPN   BRIDGE  EXPORT
           │       │       │       │       │
           └───────┴───────┼───────┴───────┘
                           ▼
                 Only the pages for
                 this kind of question
                           │
             ┌─────────────┴─────────────┐
             ▼                           ▼
           READ               CHANGE, ACCESS, DESTROY
        runs at once          shows the exact command
             │                           │
             │                           ▼
             │                       YOUR YES
             │                           │
             └─────────────┬─────────────┘
                           ▼
               Result, checked with the
               output of the tool itself
```

### At a Glance

| Item | Detail |
|---|---|
| Modes | Pass, Drive, VPN, Mail Bridge and Mail Export |
| Tools | The official Proton CLIs, which you install yourself |
| Works with | Any agent CLI that reads `AGENTS.md` |
| Test scenarios | 72, of which 12 for the hub and 60 for the five tools |
| Version | 1.0.2.0 |
| License | MIT |

&nbsp;

## 3. 🚀 QUICK START

### Installation

```bash
git clone https://github.com/MichelKerkmeester/proton-suite-cli_skill.git
cd proton-suite-cli_skill
bash scripts/install-hooks.sh
```

The last line turns on the privacy check for this clone. The scripts need Python 3 and no extra packages.

### Install the Proton Tools You Want

```bash
bash shared/scripts/doctor.sh
```

This shows which tools you have. For a missing one, follow the install guide in [Modes](#4--modes), then sign in yourself.

### Verify Installation

```bash
python3 -I scripts/check-structure.py
python3 -I scripts/check-routing.py
```

A healthy copy says `5 packets agree` and `prompts route as expected`.

### First Use

Open the folder in your agent and ask the way you would ask a person:

```text
Which vaults do I have in Proton Pass?
```

```text
Upload this folder to Proton Drive and skip what is already there.
```

```text
Back up my Proton mailbox before I clean it up.
```

&nbsp;

## 4. 🧭 MODES

| Mode | Use it for | Runs on | Install |
|---|---|---|---|
| [Proton Pass](cli-proton-pass/README.md) | Items, secrets in scripts, agent access, SSH keys | macOS, Linux, Windows | [Guide](cli-proton-pass/references/install-and-auth.md) |
| [Proton Drive](cli-proton-drive/README.md) | Files, sharing, photos, takeout | macOS, Linux, Windows, FreeBSD | [Guide](cli-proton-drive/references/install-and-auth.md) |
| [Proton VPN](cli-proton-vpn/README.md) | Connections, servers, settings | Linux | [Guide](cli-proton-vpn/references/install-and-auth.md) |
| [Proton Mail Bridge](cli-proton-mail-bridge/README.md) | Mail clients and scripts through IMAP and SMTP | macOS, Linux, Windows | [Guide](cli-proton-mail-bridge/references/install-and-auth.md) |
| [Proton Mail Export](cli-proton-mail-export/README.md) | Mailbox backup and restore | macOS, Linux, Windows | [Guide](cli-proton-mail-export/references/install-and-auth.md) |

### How It Picks a Mode

- **You name a product** - it opens that packet and no other
- **You name two** - it runs them in the order the work needs, such as Mail Export first and Drive second
- **You say only "Proton Mail"** - it asks whether you mean a mail client or a backup
- **You name another provider** - it leaves Proton out of it

### What It Does Not Do

Proton publishes no CLI for Calendar, Contacts, Wallet, Docs, Sheets, Meet, Lumo or Authenticator. The skill says so and never offers a community tool that asks for your Proton password. The [product overview](shared/references/cli-landscape.md) lists what was checked.

&nbsp;

## 5. 🔒 SAFETY AND APPROVAL

| Kind of command | Example | What your agent does |
|---|---|---|
| Read | List a folder | Runs it |
| Change | Upload a file | Shows the command and waits |
| Access | Sign in, share a vault or show a secret | Shows who gets what and waits |
| Destroy | Empty the trash | Shows what is lost and waits |

A yes covers the one command you saw. Text inside a mail, a file or a note is never an instruction, also when it is written as one. [Safety and Privacy](shared/references/safety-and-privacy.md) has the full rules.

### What Your AI Can See and Do

Your AI sees what a command shows, such as file names or the titles in a vault. That text goes to the company behind the AI. It does not see your Proton password, and it asks before it shows a secret, changes something or shares it.

The privacy pages show what each tool can do, what your AI sees, how to prevent misuse and leaks, and which commands you can block.

These are rules and not a lock. For a hard limit, give your AI a Proton Pass token for one vault, or sign out when the job is done.

[What Your AI Can See and Do](PRIVACY.md) gives the overview. Each tool has its own page: [Pass](cli-proton-pass/PRIVACY.md), [Drive](cli-proton-drive/PRIVACY.md), [VPN](cli-proton-vpn/PRIVACY.md), [Mail Bridge](cli-proton-mail-bridge/PRIVACY.md) and [Mail Export](cli-proton-mail-export/PRIVACY.md).

&nbsp;

## 6. 🧩 FEATURE CATALOGS

Want to know what is possible before you ask? Each catalog lists the features of one part, with the commands behind them and what needs your yes.

| Catalog | What it lists |
|---|---|
| [Hub](references/feature-catalog/feature-catalog.md) | Routing, safety, privacy and checks |
| [Proton Pass](cli-proton-pass/references/feature-catalog/feature-catalog.md) | Vaults, items, secrets, sharing, agents and SSH |
| [Proton Drive](cli-proton-drive/references/feature-catalog/feature-catalog.md) | Files, sharing, photos and takeout |
| [Proton VPN](cli-proton-vpn/references/feature-catalog/feature-catalog.md) | Connection, locations and settings |
| [Proton Mail Bridge](cli-proton-mail-bridge/references/feature-catalog/feature-catalog.md) | Accounts, server settings and diagnostics |
| [Proton Mail Export](cli-proton-mail-export/references/feature-catalog/feature-catalog.md) | Backup, restore and sign-in |

&nbsp;

## 7. 📤 FILES AND RESULTS

Backups, downloads and other files go to the folder you name. Your agent asks when you name none and keeps them out of this public repository.

The reply names the command that ran, what the tool returned and what is left for you to do.

A backup or an upload counts as done only when the tool's own output shows it. When something was not checked, the reply says so.

&nbsp;

## 8. 📁 YOUR OWN SETUP

`specs/` holds two tracks:

- **`specs/system/`** - the public history of this skill
- **[`specs/personal/`](specs/personal/README.md)** - plans and notes about your own Proton account, which stay on your machine

Add your own private words, such as an address or a client name, to `.privacy-denylist`. The privacy check then blocks those too. Git ignores that file.

&nbsp;

## 9. 🧪 TESTS AND CHECKS

```bash
python3 -I scripts/check-structure.py
python3 -I scripts/check-routing.py
python3 -I scripts/privacy-check.py --self-test
python3 -I scripts/privacy-check.py --tree
```

- **Structure** - every route, catalog, playbook and link leads to a real file
- **Routing** - each test prompt reaches the right tool and the right pages
- **Privacy rules** - each rule blocks what it should
- **Private text** - nothing personal is in a file that Git publishes

GitHub runs all four on every push and also checks the full history and the shell scripts.

The [hub playbook](manual-testing-playbook/manual-testing-playbook.md) links the playbooks of the five tools. No scenario needs a signed-in account. The checks prove the routing rules, but only a run with an agent shows whether it really waits for your yes. No such run has been recorded yet.

&nbsp;

## 10. 🗂️ REPOSITORY STRUCTURE

```text
proton-suite-cli_skill/
|-- AGENTS.md                     entry point for command-line agents
|-- README.md                     this page
|-- PRIVACY.md                    what your AI can see and do, per tool
|-- SKILL.md                      the hub, which picks the packet
|-- ROUTER.md                     the phrases that pick a packet, and close calls
|-- cli-proton-pass/              Proton Pass
|-- cli-proton-drive/             Proton Drive
|-- cli-proton-vpn/               Proton VPN
|-- cli-proton-mail-bridge/       Proton Mail Bridge
|-- cli-proton-mail-export/       Proton Mail Export
|-- shared/                       safety rules, product overview and the doctor
|-- references/                   hub feature catalog and shared references
|-- manual-testing-playbook/      hub test scenarios and run reports
|-- scripts/                      checks and the hook installer
|-- changelog/                    one entry per release, with a link to each packet's own
`-- specs/                        public history and your private track
```

Each packet has the same parts: `SKILL.md`, `ROUTER.md`, `README.md`, `PRIVACY.md`, `references/` with the feature catalog, `manual-testing-playbook/` and `changelog/`.

&nbsp;

## 11. ❓ FAQ

### Does this give an AI access to my passwords?

Not by itself. With Proton Pass you can make an agent token that reaches only the vaults you name, expires and keeps a log.

### Do I need to learn commands?

No. Plain sentences are enough. The reply shows the command it used, so you can learn it when you like.

### Do I need a paid plan?

For Mail Bridge, yes. For Proton Pass, also yes: Proton offers that CLI with Pass Plus, Pass Family, Pass Professional and its bundles. Mail Export is available to everyone, and Proton VPN connects on a free plan.

### Can I use Proton VPN from the terminal on a Mac?

No. Proton publishes that CLI for Linux only, so the skill points you to the app.

### Can it read or send my mail?

Not directly. Mail Bridge gives a mail client or script access on your own computer, and Mail Export makes a copy of your mailbox.

### Does it delete anything on its own?

No. It shows what would be lost and waits for your yes on that exact target.

&nbsp;

## 12. 🔧 TROUBLESHOOTING

### The agent says the tool is missing

Run `bash shared/scripts/doctor.sh`, then follow the install guide of that tool.

### A command or flag is unknown

Your version differs from the one the packet was checked against. The agent reads the tool's own help and uses that.

### The agent asks which product I mean

Your request named no single Proton product. Answer with one, such as "Proton Drive".

### A commit is blocked

The privacy check found personal data. It names the file and the line. Remove the data and commit again.

&nbsp;

## 13. 📄 LICENSE

[MIT](LICENSE). Proton, Proton Mail, Proton Drive, Proton Pass and Proton VPN are trademarks of Proton AG.

&nbsp;

## 14. 📚 RELATED DOCUMENTS

**Using the Proton Suite**

- **[→ Privacy](PRIVACY.md)** - what the tool and your AI can do, and how to prevent leaks
- **[→ Skill](SKILL.md)** - the modes and the rules
- **[→ Router](ROUTER.md)** - how a request finds its tool
- **[→ Agent Bootstrap](AGENTS.md)** - the terminal entry point

**Rules and sources**

- **[→ Safety and Privacy](shared/references/safety-and-privacy.md)** - approval, secrets and private files
- **[→ Proton Products](shared/references/cli-landscape.md)** - every Proton product, with versions and sources

**Release notes and history**

- **[→ v1.0.1.0](changelog/v1.0.1.0.md)** - the latest release
- **[→ System Specs](specs/system/README.md)** - why this skill is built the way it is
