---
title: "Proton VPN CLI Install and Authentication"
description: "Install the Proton VPN CLI on Linux, verify the release package checksum, sign in and sign out with local credential and settings notes."
trigger_phrases:
  - "install proton vpn cli"
  - "proton vpn cli checksum"
  - "proton vpn sign in"
  - "proton vpn sign out"
  - "proton vpn credentials"
  - "proton vpn debian ubuntu"
importance_tier: normal
contextType: general
version: 1.0.0.0
---

# Proton VPN CLI Install and Authentication

Open this to install the CLI on Linux, verify the release package or sign in as the operator. It also records where local files live and what is not documented.

---

## 1. OVERVIEW

### Purpose

Provide the Linux install steps, checksum check, sign-in flow and sign-out behavior for the Proton VPN CLI version 1.2.0.

### When to Use

Open before installing the CLI, before the first sign-in or when the operator changes accounts. The CLI runs on Linux only. On macOS or Windows use the Proton VPN app and do not run or invent a CLI command there. The README says the CLI cannot run beside the Proton VPN GUI app and headless setups are not supported. The README also says split tunneling is not yet available.

---

## 2. INSTALL ON LINUX

### Debian and Ubuntu

The Proton support page gives these steps.

1. Download `protonvpn-stable-release_1.0.10_all.deb` from the [Proton VPN Debian repository directory](https://repo.protonvpn.com/debian/dists/stable/main/binary-all/).
2. Check the SHA-256 digest. Run `sha256sum ./protonvpn-stable-release_1.0.10_all.deb` and compare with `c8a9fffb4ebdd63db08ce7f11c9b0ac394064ae6a210feb9ab63a0f7d8d060a7`. Do not install a file with a different digest.
3. Install the release package and refresh the package index:

```bash
sudo dpkg -i ./protonvpn-stable-release_1.0.10_all.deb && sudo apt update
```

4. Install the desktop package:

```bash
sudo apt install proton-vpn-gnome-desktop
```

This package installs the Proton VPN app and the CLI. The CLI still cannot run alongside the GUI app. Close the app before using `protonvpn`.

### Fedora

Follow the Proton support guide for Fedora: [Proton VPN CLI on Fedora](https://protonvpn.com/support/cli-fedora).

### Arch

Follow the Proton support guide for Arch: [Proton VPN for Linux on Arch](https://protonvpn.com/support/linux-vpn-arch).

### Checks after install

The source constants name `--help` and `-h` as help options. Run `protonvpn --help` to view the command list in the installed version. The Proton sources do not document a version flag or a fixed exit code list.

---

## 3. SIGN IN

The operator signs in. The agent never asks for, types or stores a password, a 2FA code or a security key PIN.

1. Open an interactive terminal on the Linux host.
2. Run `protonvpn signin alex@example.com`. The command prompts for the password with hidden input.
3. Complete the second factor. If the account supports a security key, the default flow waits for the key, asks for a button press and may ask for a hidden PIN. If several keys are present the CLI asks the operator to tap the one to use. To use an authenticator app or recovery code instead, run `protonvpn signin alex@example.com --totp`. The command prompts for a hidden `2FA Token`. If the account has no two-factor authentication, the CLI prints a message that `--totp` is ignored.
4. Complete human verification when the API asks for it. The CLI prints a browser URL. Complete the verification in the browser and press Enter in the terminal. This covers a CAPTCHA or a code sent to the recovery email or phone. The command needs an interactive terminal for this step.
5. Check the result. Success prints `Successfully signed in as '<account>'`. Run `protonvpn info` to check the account name.

Only one account can be signed in at a time. To change accounts, run `protonvpn signout` first.

---

## 4. LOCAL FILES, CREDENTIALS AND ENVIRONMENT VARIABLES

- Credential store: the Proton sources do not document where credentials are stored. The `signout` command says it clears local credentials.
- User settings: the README says user settings live under `~/.config/Proton/VPN/`.
- Logs: the README says CLI logs live under `~/.cache/Proton/VPN/logs/`. The source names the log file prefix `vpn-cli`.
- Environment variables: the Proton sources document no runtime environment variables for the CLI. The README mentions a `{GITLAB_TOKEN}` placeholder only for development package setup, not for the CLI at run time.
- Settings reset on signout. Sign out clears local credentials and ends an active VPN connection. Sign in again and set changes again.

No secret values belong on a command line, in a file, in a log or in a reply.

---

## 5. SIGN OUT AND SWITCH ACCOUNT

1. Warn that sign-out ends an active VPN connection and can cut a remote session such as SSH. Wait for a yes as a Change command.
2. Run `protonvpn signout`.
3. Read the output. If the VPN was connected, it prints `VPN connection terminated and you've been successfully signed out.` Otherwise it prints `You have been successfully signed out.`
4. Sign in again with `protonvpn signin alex@example.com`. Settings reset on signout, so check `protonvpn config list` and set what you need.

---

## 6. UNINSTALL

The Proton sources do not document an uninstall command for `proton-vpn-gnome-desktop` or the CLI. Use your Linux distribution's package management process. Do not invent a removal command in this packet.

---

## 7. RELATED RESOURCES

- [`../SKILL.md`](../SKILL.md): packet rules and approval flow.
- [`command-reference.md`](./command-reference.md): every command and flag with its risk class.
- [`vpn-workflows.md`](./vpn-workflows.md): end-to-end tasks with approval points and checks.
- [`troubleshooting.md`](./troubleshooting.md): symptoms, causes, fixes and documentation differences.
- [`safety-and-privacy.md`](../../shared/references/safety-and-privacy.md): shared risk classes and secret rules.
