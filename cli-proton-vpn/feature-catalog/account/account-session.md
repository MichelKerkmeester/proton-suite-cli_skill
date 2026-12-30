---
title: "Manage the account session"
description: "Show the signed-in account name and sign out with local credential clearing and a settings reset."
trigger_phrases:
  - "Manage the account session"
  - "protonvpn signout"
  - "protonvpn info"
  - "proton vpn sign out"
version: 1.0.1.0
---

# Manage the account session (protonvpn info, protonvpn signout)

## 1. OVERVIEW

Show the signed-in account name and sign out with local credential clearing and a settings reset.

`info` reports the account name without a secret value. `signout` ends the session and clears local state, so it needs a yes on the exact command.

---

## 2. HOW IT WORKS

### Commands And Results

`protonvpn info` is Read and has no flags. It prints `Account: '<account>'` and no secret value.

`protonvpn signout` is Change and has no flags. It terminates an active VPN connection and prints `VPN connection terminated and you've been successfully signed out.` Otherwise it prints `You have been successfully signed out.` Sign-out clears local credentials and settings reset on signout. Only one account can be signed in at a time, so sign-out comes before changing accounts.

### Risk And Approval

`info` is Read and runs when requested. `signout` is Change. The agent shows the exact command, warns that it ends an active VPN connection and can cut a remote session such as SSH and tells the operator that settings reset. It waits for a yes on `protonvpn signout` before running it.

### Known Gaps

The Proton sources do not document the credential store path. No command in this CLI deletes data for good and no command gives access to another person. Sign-out is the Change that clears local credentials and resets settings. The Proton sources also do not document an uninstall command.

---

## 3. SOURCE FILES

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

---

## 4. SOURCE METADATA

- Group: Account
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `account/account-session.md`

Related references:
- [sign-in.md](sign-in.md) - operator sign-in and credential handling
- [vpn-settings.md](../settings/vpn-settings.md) - settings that reset on sign-out
