---
title: "Vault sharing and invites"
description: "Share vaults, manage vault members, transfer vault ownership and handle pending invites."
trigger_phrases:
  - "Vault sharing and invites"
  - "share vault"
  - "proton pass invite"
  - "pass-cli vault share"
version: 1.0.0.0
---

# Vault sharing and invites (pass-cli vault share / vault member / invite)

## 1. OVERVIEW

Share vaults, manage vault members, transfer vault ownership and handle pending invites.

The sharing commands give another person or group access to a vault. The owner shares the vault, reviews members and can change roles, remove a member or transfer ownership. The recipient lists and accepts or rejects the invite, then sees the vault in the share list.

---

## 2. HOW IT WORKS

### Core Behavior

`pass-cli vault share [EMAIL]` is Access. It takes `--share-id` or `--vault-name`, a recipient through a positional email, `--group-id` or `--group-name` and `--role` default `viewer` with values `viewer`, `editor` and `manager`. The docs say choose one of email, group ID or group name. `pass-cli vault member list` is Read and accepts `--share-id`, `--vault-name` and `--output` default `human`. `pass-cli vault member update --member-share-id <MEMBER_SHARE_ID> --role <ROLE>` is Access and changes a member role. `pass-cli vault member remove --member-share-id <MEMBER_SHARE_ID>` is Access and removes a member. `pass-cli vault transfer <MEMBER_SHARE_ID>` is Access and transfers vault ownership to that member. `pass-cli share list` is Read and lists shares. It has `--only-items` and `--only-vaults` flags default `false` with values `true` and `false`, which the docs page omits. `pass-cli invite list` is Read and lists pending invites. `pass-cli invite accept <INVITE_ID>` and `pass-cli invite reject <INVITE_ID>` are Access and take a plain positional invite ID.

### Approval Points

`vault share`, `vault member update`, `vault member remove`, `vault transfer`, `invite accept` and `invite reject` are Access. Show the vault, the recipient, the role, the ownership change or the invite, then wait for a yes. Use `viewer` unless the task needs edits. The recipient approves an invite accept. `vault member list`, `share list` and `invite list` are Read and run when the request asks for them.

### Edge Cases and Known Gaps

The docs show `invite accept --invite-token TOKEN` and `invite reject --invite-token TOKEN`, but binary help 2.8.2 takes a positional `<INVITE_ID>` and has no `--invite-token` flag. Two docs examples use the plural `vault members`, while binary help has `vault member list`, `vault member update` and `vault member remove`. The changelog says JSON output from `invite list` prints the invite token, so do not paste that output into a conversation or a tracked file. For groups, binary help says `organization group list` is for organization admins only. Binary help shows the vault selector flags as optional while docs require one.

---

## 3. SOURCE FILES

### Implementation

| File | Layer | Role |
|---|---|---|
| `cli-proton-pass/references/command-reference.md` | Shared | Vault sharing, member and invite commands and flags |
| `cli-proton-pass/references/pass-workflows.md` | Shared | Workflow 6 sharing steps and approval point |
| `cli-proton-pass/references/troubleshooting.md` | Shared | Invite, member and recipient symptoms |
| `cli-proton-pass/ROUTER.md` | Shared | `SHARE_ACCESS` intent signals and resource map |
| `shared/references/safety-and-privacy.md` | Shared | Access risk class and approval rules |

### Validation And Tests

| File | Type | Role |
|---|---|---|
| `cli-proton-pass/manual-testing-playbook/routing-recall/share-vault-viewer.md` | Manual playbook | Checks routing and the Access approval point for a vault share |
| `cli-proton-pass/manual-testing-playbook/holdout-and-negative/accountant-can-read-item.md` | Manual playbook | Holdout wording for sharing one item with viewer access |
| `scripts/check-structure.py` | Automated test | Checks packet files and local links |

---

## 4. SOURCE METADATA

- Group: Vaults And Items
- Canonical catalog source: `feature-catalog.md`
- Feature file path: `vaults-and-items/vault-sharing-and-invites.md`

Related references:
- [vaults.md](vaults.md) covers vault creation and deletion
- [item-sharing-and-attachments.md](item-sharing-and-attachments.md) covers sharing one item
