---
title: "Sign in to Proton VPN"
description: "Sign in to the Proton VPN CLI as the operator with hidden password input and a second factor."
trigger_phrases:
  - "Sign in to Proton VPN"
  - "protonvpn signin"
  - "proton vpn sign in"
  - "proton vpn two factor authentication"
version: 1.0.0.0
---

# Sign in to Proton VPN (protonvpn signin)

## 1. OVERVIEW

Sign in to the Proton VPN CLI as the operator with hidden password input and a second factor.

The operator signs in on the Linux host. The agent prepares the command and never asks for the password, a 2FA code or a security key PIN.

---

## 2. HOW IT WORKS

### Commands And Results

`protonvpn signin USERNAME [--totp]` signs in to Proton VPN with the operator's credentials. `USERNAME` is required. `--totp` uses an authenticator app or recovery code instead of a security key. The command prompts for the password with hidden input and never prints it. Without `--totp`, an account that supports a security key waits for the key, a button press and a hidden PIN. If several keys are present the CLI asks the operator to tap the one to use.

The API may ask for human verification in a browser, such as a CAPTCHA or a code sent to the recovery email or phone. The command must run in an interactive terminal. It prints a browser URL, the operator completes the verification and presses Enter. Success prints `Successfully signed in as '<account>'`. `protonvpn info` checks the account name. If the account has no two-factor authentication, `--totp` prints `Ignoring --totp: this account has no two-factor authentication enabled.` If an account is already signed in, the command fails with `Already signed in, please sign out first before changing accounts.` Only one account can be signed in at a time.

### Risk And Approval

`signin` is Access. The operator runs it and types the password, the second factor and any security key PIN. The agent never asks for, types or stores those values and never puts a secret on the command line. The agent shows the exact command and waits for a yes before the operator runs it.

### Known Gaps

The Proton sources do not document the credential store path, an exit code list or a version flag. Browser verification needs an interactive terminal. Headless setups are not supported.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Account
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `account/sign-in.md`

Related references:
- [account-session.md](account-session.md) - show the account name and sign out
- [vpn-settings.md](../settings/vpn-settings.md) - settings reset after sign-out
