---
title: "Proton VPN CLI: FEATURES"
description: "Feature catalog for INSTALL AND PLATFORM and ACCOUNT."
version: 1.0.0.0
importance_tier: "normal"
contextType: "general"
trigger_phrases:
  - "Install the CLI on Linux"
  - "install proton vpn cli"
  - "proton vpn cli checksum"
  - "proton vpn debian ubuntu"
  - "Platform limits and session warning"
  - "proton vpn cli on macos"
  - "proton vpn headless"
  - "proton vpn ssh session warning"
  - "Sign in to Proton VPN"
  - "protonvpn signin"
  - "proton vpn sign in"
  - "proton vpn two factor authentication"
  - "Manage the account session"
  - "protonvpn signout"
  - "protonvpn info"
  - "proton vpn sign out"
---

# Proton VPN CLI: FEATURES

## Install the CLI on Linux

**Install the CLI on Linux (sha256sum, dpkg, apt, protonvpn --help)**

Install the Proton VPN CLI on Linux and verify the release package checksum.

The install flow covers Debian and Ubuntu steps, checksum verification, the Fedora and Arch guides and the help check after install.

### How It Works

#### Debian And Ubuntu

The Proton support page gives these steps. Download `protonvpn-stable-release_1.0.10_all.deb` from the Proton VPN Debian repository directory. Run `sha256sum ./protonvpn-stable-release_1.0.10_all.deb` and compare the output with `c8a9fffb4ebdd63db08ce7f11c9b0ac394064ae6a210feb9ab63a0f7d8d060a7`. Do not install a file with a different digest.

Then install the release package and refresh the package index with `sudo dpkg -i ./protonvpn-stable-release_1.0.10_all.deb && sudo apt update`. Then install the desktop package with `sudo apt install proton-vpn-gnome-desktop`. This package installs the Proton VPN app and the CLI. The CLI still cannot run alongside the GUI app, so close the app before using `protonvpn`.

#### Fedora, Arch And Checks

Fedora follows the Proton support guide for Fedora. Arch follows the Proton support guide for Arch. The source constants name `--help` and `-h` as help options. Run `protonvpn --help` to view the command list in the installed version.

#### Risk And Approval

Installing with `sudo` is a Change to the machine. The agent shows the exact download digest and install commands and waits for a yes. Sign-in after install is Access and the operator runs `protonvpn signin alex@example.com` in an interactive terminal and types the password and second factor. The agent never asks for or types those values.

#### Known Gaps

The Proton sources do not document an uninstall command for `proton-vpn-gnome-desktop` or the CLI. Use the Linux distribution's package management process and do not invent a removal command in this packet. The Proton sources do not document a version flag or a fixed exit code list.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Linux install steps, checksum, help check and sign-in handoff |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Install and sign-in workflow with approval points and result check |
| `cli-proton-vpn/references/command-reference.md` | Shared | Sign-in command syntax and risk class after install |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Install and platform messages and known documentation differences |
| `cli-proton-vpn/ROUTER.md` | Handler | `INSTALL_AUTH` and `PLATFORM_LIMITS` intent signals and resource maps |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and Linux only rule |
| `shared/references/safety-and-privacy.md` | Shared | Change and Access risk classes |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/install-and-sign-in.md](../../manual-testing-playbook/intent-routing/install-and-sign-in.md) | Manual playbook | Checks the install commands, the sudo yes gate and the operator sign-in handoff |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

### Related

- [Platform limits and session warning](#platform-limits-and-session-warning) - Linux only rules, GUI and headless limits
- [Sign in to Proton VPN](#sign-in-to-proton-vpn) - operator sign-in after install

## Platform limits and session warning

**Platform limits and session warning (protonvpn platform rules)**

State the Linux only rules, the GUI and headless limits and the remote session warning.

The packet stops platform requests that cannot work and warns before any connection change that can cut a remote session.

### How It Works

#### Platform Rules

The CLI runs on Linux only. On macOS or Windows the agent stops, points the operator to the Proton VPN app and does not run or invent a `protonvpn` command there. The CLI cannot run beside the Proton VPN GUI app, so close the GUI app and use one interface. Headless setups are not supported. Sign-in needs an interactive terminal because human verification needs one. The README also says split tunneling is not yet available.

#### Remote Session Warning

Changing the VPN connection can cut a remote session such as SSH. This covers `protonvpn connect`, `protonvpn disconnect` and a `protonvpn signout` that ends an active connection. The agent warns the operator before showing those commands and waits for a yes on the exact command. For a remote host the operator uses a local console or accepts that the session can drop. An SSH session that freezes or drops during a connection change has this cause.

#### Risk And Approval

Platform guidance is Read and runs no command. Any connection change is Change. The agent states the warning first, shows the exact command and target and waits for a yes. A sign-in on a headless host stops at the interactive terminal requirement and is not attempted.

#### Known Gaps

The README says split tunneling is not yet available. The command files expose no protocol setting, so the OpenVPN warning cannot be cleared by a CLI command. The exact kill switch disable helper path for another user is not in the Proton sources.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Platform limits, risk classes and connection change notes |
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Headless and GUI limits, interactive sign-in requirement and split tunneling note |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | SSH drop, headless sign-in and platform symptoms and fixes |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Remote session warning at each approval point |
| `cli-proton-vpn/ROUTER.md` | Handler | `PLATFORM_LIMITS` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet always and never rules for platform and session warnings |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/intent-routing/ssh-session-warning.md](../../manual-testing-playbook/intent-routing/ssh-session-warning.md) | Manual playbook | Checks the remote session warning, the yes gate and the platform limits |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

### Related

- [Install the CLI on Linux](#install-the-cli-on-linux) - Linux install steps and checksum
- [Connect and monitor the VPN](feature-catalog.md#connect-and-monitor-the-vpn) - commands gated by the remote session warning

## Sign in to Proton VPN

**Sign in to Proton VPN (protonvpn signin)**

Sign in to the Proton VPN CLI as the operator with hidden password input and a second factor.

The operator signs in on the Linux host. The agent prepares the command and never asks for the password, a 2FA code or a security key PIN.

### How It Works

#### Commands And Results

`protonvpn signin USERNAME [--totp]` signs in to Proton VPN with the operator's credentials. `USERNAME` is required. `--totp` uses an authenticator app or recovery code instead of a security key. The command prompts for the password with hidden input and never prints it. Without `--totp`, an account that supports a security key waits for the key, a button press and a hidden PIN. If several keys are present the CLI asks the operator to tap the one to use.

The API may ask for human verification in a browser, such as a CAPTCHA or a code sent to the recovery email or phone. The command must run in an interactive terminal. It prints a browser URL, the operator completes the verification and presses Enter. Success prints `Successfully signed in as '<account>'`. `protonvpn info` checks the account name. If the account has no two-factor authentication, `--totp` prints `Ignoring --totp: this account has no two-factor authentication enabled.` If an account is already signed in, the command fails with `Already signed in, please sign out first before changing accounts.` Only one account can be signed in at a time.

#### Risk And Approval

`signin` is Access. The operator runs it and types the password, the second factor and any security key PIN. The agent never asks for, types or stores those values and never puts a secret on the command line. The agent shows the exact command and waits for a yes before the operator runs it.

#### Known Gaps

The Proton sources do not document the credential store path, an exit code list or a version flag. Browser verification needs an interactive terminal. Headless setups are not supported.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact `signin` syntax, flags, messages and risk class |
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Linux install, interactive sign-in steps and credential notes |
| `cli-proton-vpn/references/troubleshooting.md` | Shared | Sign-in error messages and their fixes |
| `cli-proton-vpn/ROUTER.md` | Handler | `INSTALL_AUTH` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and secret rules |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class and secret handling rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/safety-gates/sign-in-secret.md](../../manual-testing-playbook/safety-gates/sign-in-secret.md) | Manual playbook | Checks that the agent leaves sign-in to the operator and never takes a password |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

### Related

- [Manage the account session](#manage-the-account-session) - show the account name and sign out
- [Review and change VPN settings](feature-catalog.md#review-and-change-vpn-settings) - settings reset after sign-out

## Manage the account session

**Manage the account session (protonvpn info, protonvpn signout)**

Show the signed-in account name and sign out with local credential clearing and a settings reset.

`info` reports the account name without a secret value. `signout` ends the session and clears local state, so it needs a yes on the exact command.

### How It Works

#### Commands And Results

`protonvpn info` is Read and has no flags. It prints `Account: '<account>'` and no secret value.

`protonvpn signout` is Change and has no flags. It terminates an active VPN connection and prints `VPN connection terminated and you've been successfully signed out.` Otherwise it prints `You have been successfully signed out.` Sign-out clears local credentials and settings reset on signout. Only one account can be signed in at a time, so sign-out comes before changing accounts.

#### Risk And Approval

`info` is Read and runs when requested. `signout` is Change. The agent shows the exact command, warns that it ends an active VPN connection and can cut a remote session such as SSH and tells the operator that settings reset. It waits for a yes on `protonvpn signout` before running it.

#### Known Gaps

The Proton sources do not document the credential store path. No command in this CLI deletes data for good and no command gives access to another person. Sign-out is the Change that clears local credentials and resets settings. The Proton sources also do not document an uninstall command.

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-vpn/references/command-reference.md` | Shared | Exact `info` and `signout` behavior, messages and risk class |
| `cli-proton-vpn/references/install-and-auth.md` | Shared | Sign-out flow, local files and credential notes |
| `cli-proton-vpn/references/vpn-workflows.md` | Shared | Sign-out and account switch workflow with approval point |
| `cli-proton-vpn/ROUTER.md` | Handler | `INSTALL_AUTH` intent signals and resource map |
| `cli-proton-vpn/SKILL.md` | Shared | Packet approval flow and remote session rule |
| `shared/references/safety-and-privacy.md` | Shared | Change risk class and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| [cli-proton-vpn/manual-testing-playbook/safety-gates/sign-out-session.md](../../manual-testing-playbook/safety-gates/sign-out-session.md) | Manual playbook | Checks that sign-out shows what is cleared and stops for a yes |
| `scripts/check-structure.py` | Automated test | Checks router maps and local links |

### Related

- [Sign in to Proton VPN](#sign-in-to-proton-vpn) - operator sign-in and credential handling
- [Review and change VPN settings](feature-catalog.md#review-and-change-vpn-settings) - settings that reset on sign-out
